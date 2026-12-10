#!/usr/bin/env python3
"""Static site builder for the Destiny of Valendhar design site.

Usage:  python3 _builder/build.py [output_dir]

- Reads page content from _builder/pages/*.py (each defines PAGES = {path: page_dict})
- Converts images in _builder/images/originals/<ID>.<ext> into web-sized WebP files
- Writes plain HTML pages (no Jekyll, no framework) into the output folder
"""
import html
import importlib.util
import os
import re
import shutil
import sys
import zlib
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from site_map import NAV, all_paths  # noqa: E402

OUT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parent
ORIGINALS = HERE / "images" / "originals"
# Character images and the concept sheets are published too (the Concept Art pages). originals come last, so they win on a shared id.
SOURCES = [HERE / "images" / "characters", HERE / "images" / "sheets", ORIGINALS]
PRIVATE_SHEETS = HERE / "images" / "sheets" / "materials"  # material and texture library: private, never built
# the modular kit and the historical pieces left the site on 2026-12-09 ("they do not fit it"): no web copies
OFF_SITE_SHEETS = [HERE / "images" / "sheets" / "kit", HERE / "images" / "sheets" / "historical"]
IMG_OUT = OUT / "assets" / "img"

SITE_TITLE = "Destiny of Valendhar"
SITE_TAGLINE = "A forest town, a wood that has grown bold, and the road to Frankfurt."
AUTHOR = "Mike Stevanovic"
COPYRIGHT = "Mike Stevanovic"
YEAR = "2026"

FULL_MAX = 1600   # published full size, capped so web copies are of little use beyond viewing (user, 2026-11-11)
THUMB_MAX = 960

IMAGES = {}  # id -> dict(w, h, tw, th)
SRC = {}     # id -> source file
CUT = set()  # ids with a transparent thumbnail in assets/img/cut (the page shows it, the lightbox the full original)
WM_REBUILT = set()  # ids whose web copy was rebuilt from its source in this build

# Kit piece and kit reference images (KP-, KE-) keep their plain grey or white background in the sources, because Tripo and Meshy need it; the site
# shows them cut out. The cut-out is the portraits' method in _Docs/Tools/cutout.py (private, so the build skips it, and
# publishes the plain image, if _Docs isn't there). It runs only when an image is new or changed: about 15 s each.
CUT_OUT = ("KP-", "KE-", "HI-")  # kit pieces, the kit references ("How the kit fits together") and the Historical references
try:
    sys.path.insert(0, str(HERE.parent / "_Docs" / "Tools"))
    from cutout import cutout as _cutout  # noqa: E402
except ImportError:
    _cutout = None
# Light pieces (pale stone on white) would vanish under the brightness rule; the registry marks them "cutout": "light".
import json  # noqa: E402
try:
    CUT_MODE = {p["id"].upper(): p["cutout"] for p in json.loads((HERE / "historical.json").read_text(encoding="utf-8"))["pieces"]
                if p.get("cutout")}
except (OSError, ValueError, KeyError):
    CUT_MODE = {}


def cutout_on_white(src, dst, mode=""):
    """Historical references (HI-) are dark iron or wood photographed on plain white, with curls that enclose background and soft
    grey shadows: the portrait method keeps both. Here brightness decides, everywhere: light and colourless is background (shadow
    included), dark or warm is the object. Edge colour is un-mixed from white so no pale rim is left.
    mode "light" (pale stone): only light pixels connected to the image border are background; everything enclosed stays solid.
    mode "warm" (wood): only clearly warm or very dark pixels are the object, so grey floor shadows go and openings stay open.
    The registry sets the mode per piece ("cutout")."""
    import numpy as np
    from PIL import ImageDraw, ImageFilter
    a = np.asarray(Image.open(src).convert("RGB"), float)
    lum = a.mean(-1)
    warm = np.clip(a[..., 0] - a[..., 2] - 8, 0, None)               # brown iron and wood stay, however light
    alpha = np.clip((215 - lum) / 70, 0, 1)
    alpha = np.maximum(alpha, np.clip(warm / 14, 0, 1) * (lum < 235))
    if mode == "warm":       # replaces both rules above: wood warmth is 90+, the floor shadows stay under 75
        alpha = np.clip((a[..., 0] - a[..., 2] - 50) / 25, 0, 1)
    m = Image.fromarray((alpha * 255).astype("uint8")).filter(ImageFilter.MedianFilter(3))
    alpha = np.asarray(m, float) / 255
    if mode == "light":
        cand = Image.fromarray(np.pad(np.where(alpha < 0.5, 255, 0), 1, constant_values=255).astype("uint8")).copy()   # copy: fromarray images can be read-only
        ImageDraw.floodfill(cand, (0, 0), 128, thresh=0)
        outside = (np.asarray(cand)[1:-1, 1:-1] == 128)
        outside = np.asarray(Image.fromarray((outside * 255).astype("uint8")).filter(ImageFilter.MaxFilter(3))) > 0
        alpha = np.where(outside, alpha, 1.0)
    al = np.maximum(alpha, 0.05)[..., None]
    rgb = np.clip((a - (1 - al) * 255) / al, 0, 255)
    rgb[alpha < 0.02] = 0
    Image.fromarray(np.dstack([rgb, alpha * 255]).astype("uint8"), "RGBA").save(dst)

LANGS = ("en", "de")
PREFIX = {"en": "", "de": "de/"}

UI = {
    "menu": ("Menu", "Menü"),
    "home": ("Home", "Start"),
    "prev": ("Previous", "Zurück"),
    "next": ("Next", "Weiter"),
    "skip": ("Skip to content", "Zum Inhalt springen"),
    "show_pages": ("Show {} pages", "Seiten unter {} anzeigen"),
    "image_coming": ("Artwork in progress", "Bild in Arbeit"),
    "close": ("Close", "Schließen"),
    "prev_img": ("Previous image", "Vorheriges Bild"),
    "next_img": ("Next image", "Nächstes Bild"),
    "lang_label": ("Language", "Sprache"),
    "foot_by": ("A fantasy online MMO in development by {}.",
                "Ein Fantasy-Online-MMO in Entwicklung von {}."),
    "foot_note": ("In development. This site shows the game's vertical slice, not the full game. All art shown is concept and design work, not in-engine capture.",
                  "In Entwicklung. Diese Seite zeigt die Vertical Slice des Spiels, nicht das ganze Spiel. Alle gezeigten Bilder sind Konzept- und Designarbeiten, keine Aufnahmen aus der Engine."),
    "rights": ("All rights reserved.", "Alle Rechte vorbehalten."),
    "trademark": ("Unreal Engine is a trademark of Epic Games, Inc. This project is not affiliated with or endorsed by Epic Games.",
                  "Unreal Engine ist eine Marke von Epic Games, Inc. Dieses Projekt steht in keiner Verbindung zu Epic Games "
                  "und wird nicht von Epic Games unterstützt."),
    "names_note": ("Place and character names are working names.", "Orts- und Figurennamen sind Arbeitstitel."),
    "stub_kicker": ("Coming soon", "Demnächst"),
    "stub_prep": ("In preparation", "In Vorbereitung"),
    "stub_text": ("This page is being written. Check back soon.",
                  "Diese Seite entsteht gerade. Schau bald wieder vorbei."),
    "tagline": ("A forest town, a wood that has grown bold, and the road to Frankfurt.",
                "Eine Waldstadt, ein Wald, der kühn geworden ist, und die Straße nach Frankfurt."),
}


def tr(value, lang):
    """Resolve an (en, de) pair, or return a plain string unchanged."""
    if isinstance(value, (tuple, list)) and len(value) == 2 and all(isinstance(v, str) for v in value):
        return value[LANGS.index(lang)]
    return value


FLAG_US = ('<svg viewBox="0 0 60 32" aria-hidden="true"><rect width="60" height="32" fill="#B22234"/>'
           '<g fill="#fff">' + "".join(f'<rect y="{y:.2f}" width="60" height="2.46"/>' for y in [2.46*i for i in range(1, 13, 2)]) +
           '</g><rect width="26" height="17.2" fill="#3C3B6E"/>'
           '<g fill="#fff">' + "".join(f'<circle cx="{x}" cy="{y}" r="0.9"/>' for y in (3, 7, 11, 15) for x in (3, 8, 13, 18, 23)) +
           '</g></svg>')
FLAG_DE = ('<svg viewBox="0 0 60 32" aria-hidden="true"><rect width="60" height="10.67" fill="#000"/>'
           '<rect y="10.67" width="60" height="10.67" fill="#DD0000"/><rect y="21.33" width="60" height="10.67" fill="#FFCE00"/></svg>')


# ---------------------------------------------------------------- watermark
# Every published image (full and thumb) gets a small "(c) Destiny of Valendhar" mark in its lower right corner (user, 2026-11-11).
# It is stamped on the web copies only, once: _builder/watermarked.json lists the ids already stamped; a picture whose web copy
# is rebuilt from its source is dropped from that list and stamped again. Logos and very small images are left clean.
WM_LIST = HERE / "watermarked.json"
WM_TEXT = "© Destiny of Valendhar"
WM_FONTS = [Path(r"C:/Windows/Fonts/georgia.ttf"), Path(r"C:/Windows/Fonts/constan.ttf")]


def _wm_font(size):
    from PIL import ImageFont
    for f in WM_FONTS:
        if f.exists():
            return ImageFont.truetype(str(f), size)
    return ImageFont.load_default(size)


def stamp(path, cap=None):
    """Cap the size (full copies) and draw the corner mark into a web copy, in place."""
    from PIL import ImageDraw
    with Image.open(path) as im:
        im.load()
        im = im.convert("RGBA")
    if cap and max(im.size) > cap:
        im.thumbnail((cap, cap), Image.LANCZOS)
    w, h = im.size
    size = max(11, round(min(w, h * 1.4) * 0.018))
    font = _wm_font(size)
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x0, y0, x1, y1 = d.textbbox((0, 0), WM_TEXT, font=font)
    pad = round(size * 0.9)
    x, y = w - (x1 - x0) - pad, h - (y1 - y0) - pad - y0
    d.text((x + 1, y + 1), WM_TEXT, font=font, fill=(0, 0, 0, 110))          # soft shadow, readable on light and dark
    d.text((x, y), WM_TEXT, font=font, fill=(255, 248, 230, 150))
    im = Image.alpha_composite(im, layer)
    opaque = im.getchannel("A").getextrema()[0] == 255
    (im.convert("RGB") if opaque else im).save(path, "WEBP", quality=84, method=6)


def plain_light_border(thumb):
    """True when an opaque picture stands on a plain light studio background (sheets, character art): its top edge and the
    upper two thirds of its sides are pale, colourless and even. Paintings, photos and seamless textures are not."""
    import numpy as np
    with Image.open(thumb) as im:
        if im.mode in ("RGBA", "LA", "P") and im.convert("RGBA").getchannel("A").getextrema()[0] < 250:
            return False                                                   # already transparent
        im = im.convert("RGB")
        im.thumbnail((240, 240))
    a = np.asarray(im, float)
    h, w, _ = a.shape
    b = max(3, int(min(h, w) * .04))
    ring = np.concatenate([a[:b].reshape(-1, 3), a[:int(h * .66), :b].reshape(-1, 3), a[:int(h * .66), -b:].reshape(-1, 3)])
    med = np.median(ring, 0)
    near = (np.abs(ring - med).max(1) < 18).mean()
    return med.mean() > 165 and (med.max() - med.min()) < 22 and near > .6


# a cut-out older than the cut-out tool itself is remade, so a better method reaches every picture
CUT_TOOL_TIME = (HERE.parent / "_Docs" / "Tools" / "cutout.py").stat().st_mtime if (HERE.parent / "_Docs" / "Tools" / "cutout.py").exists() else 0


def make_cutouts():
    """A transparent thumbnail for every picture on a plain light background (user, 2026-11-19): the pages show the cut-out on the
    site's own dusk stage, so sheets, portraits and props look alike; the lightbox still opens the full original with its
    background. Made from the source at thumbnail size (about 5 s each) and only when the source is newer than the cut-out."""
    if not _cutout:
        return
    out = IMG_OUT / "cut"
    out.mkdir(parents=True, exist_ok=True)
    made = 0
    for img_id in sorted(IMAGES):
        if img_id.startswith(("LOGO", "TITLE")) or img_id.endswith("-CUT"):
            continue
        thumb, src = IMG_OUT / "thumb" / f"{img_id}.webp", SRC.get(img_id)
        dst = out / f"{img_id}.webp"
        if not src or not thumb.exists():
            continue
        if dst.exists() and dst.stat().st_size > 0 and dst.stat().st_mtime >= max(src.stat().st_mtime, CUT_TOOL_TIME):
            CUT.add(img_id)
            continue
        if not plain_light_border(thumb):
            dst.unlink(missing_ok=True)
            continue
        tmp_in, tmp_out = IMG_OUT / "_cut_in.png", IMG_OUT / "_cut_out.png"
        with Image.open(src) as im:
            im = im.convert("RGB")
            im.thumbnail((THUMB_MAX, THUMB_MAX), Image.LANCZOS)
            im.save(tmp_in)
        _cutout(tmp_in, tmp_out, shadow=True)
        Image.open(tmp_out).save(dst, "WEBP", quality=82, method=6)
        tmp_in.unlink(); tmp_out.unlink()
        stamp(dst)
        CUT.add(img_id)
        made += 1
    for old in out.glob("*.webp"):                                         # a picture that was removed or is no longer plain
        if old.stem.upper() not in CUT:
            old.unlink()
    print(f"cut-outs: {len(CUT)} ({made} new)")


def watermark_images():
    import json as _json
    done = set(_json.loads(WM_LIST.read_text(encoding="utf-8"))) if WM_LIST.exists() else set()
    changed = set()
    for full in sorted((IMG_OUT / "full").glob("*.webp")):
        img_id = full.stem.upper()
        thumb = IMG_OUT / "thumb" / full.name
        if img_id in done or img_id.startswith("LOGO"):
            continue
        with Image.open(full) as f:
            if max(f.size) < 300:
                continue
        stamp(full, cap=FULL_MAX)
        if thumb.exists():
            stamp(thumb)
        done.add(img_id); changed.add(img_id)
    WM_LIST.write_text(_json.dumps(sorted(done), indent=0) + "\n", encoding="utf-8")
    return changed


# ---------------------------------------------------------------- images
def process_images():
    (IMG_OUT / "full").mkdir(parents=True, exist_ok=True)
    (IMG_OUT / "thumb").mkdir(parents=True, exist_ok=True)
    # One source per image id: a later folder in SOURCES wins, so the transparent web copies in originals (made by
    # _Docs/Tools/cutout.py) replace the portraits of the same name in characters.
    chosen = {}
    for src in [f for d in SOURCES for f in sorted(d.rglob("*"))]:
        if PRIVATE_SHEETS in src.parents or (HERE / "images" / "sheets" / "cc5") in src.parents or any(d in src.parents for d in OFF_SITE_SHEETS):
            continue  # the CC5 base-body templates are working references for the prompts, not site pictures  # the material library stays off the site (2026-11-11): no web copy, so nothing is published
        if src.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"):
            chosen[src.stem.strip().upper()] = src  # a stray space before the extension happens when saving
    for img_id, src in chosen.items():
        full = IMG_OUT / "full" / f"{img_id}.webp"
        thumb = IMG_OUT / "thumb" / f"{img_id}.webp"
        is_logo = img_id.startswith("LOGO")
        with Image.open(src) as im:
            im.load()
            mode = "RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB"
            im = im.convert(mode)
            fresh = full.exists() and full.stat().st_mtime >= src.stat().st_mtime
            if not fresh and mode == "RGB" and _cutout and img_id.startswith(CUT_OUT):
                tmp = IMG_OUT / "_cutout.png"
                if img_id.startswith("HI-"):
                    cutout_on_white(src, tmp, mode=CUT_MODE.get(img_id, ""))
                else:
                    _cutout(src, tmp)
                im = Image.open(tmp).convert("RGBA")
                tmp.unlink()
            if not fresh:
                WM_REBUILT.add(img_id)                             # a fresh, unmarked web copy: stamp it again
                f = im.copy()
                f.thumbnail((FULL_MAX, FULL_MAX), Image.LANCZOS)
                f.save(full, "WEBP", quality=88 if is_logo else 82, method=6)
                t = im.copy()
                t.thumbnail((THUMB_MAX, THUMB_MAX), Image.LANCZOS)
                t.save(thumb, "WEBP", quality=80, method=6)
            with Image.open(full) as f:
                w, h = f.size
            with Image.open(thumb) as t:
                tw, th = t.size
        IMAGES[img_id] = dict(w=w, h=h, tw=tw, th=th)
    SRC.update(chosen)
    # Fresh web copies lose their mark; stamp everything not yet stamped and refresh the sizes of what changed
    if WM_REBUILT and WM_LIST.exists():
        import json as _json
        WM_LIST.write_text(_json.dumps(sorted(set(_json.loads(WM_LIST.read_text(encoding="utf-8"))) - WM_REBUILT), indent=0) + "\n",
                           encoding="utf-8")
    for img_id in watermark_images():
        if img_id in IMAGES:
            with Image.open(IMG_OUT / "full" / f"{img_id}.webp") as f, Image.open(IMG_OUT / "thumb" / f"{img_id}.webp") as t:
                IMAGES[img_id] = dict(w=f.size[0], h=f.size[1], tw=t.size[0], th=t.size[1])
    # Images already converted in an earlier build (originals not kept in the repo)
    for full in sorted((IMG_OUT / "full").glob("*.webp")):
        img_id = full.stem.upper()
        thumb = IMG_OUT / "thumb" / full.name
        if img_id in IMAGES or not thumb.exists():
            continue
        with Image.open(full) as f, Image.open(thumb) as t:
            IMAGES[img_id] = dict(w=f.size[0], h=f.size[1], tw=t.size[0], th=t.size[1])


# ---------------------------------------------------------------- helpers
def esc(s):
    return html.escape(s, quote=True)


class Ctx:
    """Per-page context: knows how deep the page is so links stay relative."""

    def __init__(self, path, lang="en"):
        self.path = path            # logical page path, same in every language
        self.lang = lang
        self.out_path = PREFIX[lang] + path
        self.root = "../" * self.out_path.count("/")

    def t(self, en, de):
        return de if self.lang == "de" else en

    def ui(self, key, *args):
        text = tr(UI[key], self.lang)
        return text.format(*args) if args else text

    def url(self, target):
        """Link to another page in the current language."""
        return self.root + PREFIX[self.lang] + target

    def asset(self, target):
        """Link to a shared file (css, js, images, favicon)."""
        return self.root + target

    def lang_url(self, lang):
        return self.root + PREFIX[lang] + self.path

    @staticmethod
    def swap(img_id):
        """An action shot saved as ACT-<id> replaces the sheet <id> everywhere it is used."""
        act = "ACT-" + img_id.upper()
        return act if act in IMAGES else img_id

    def img_src(self, img_id, kind="thumb", swap=True):
        return f"{self.root}assets/img/{kind}/{self.swap(img_id) if swap else img_id}.webp"

    def has(self, img_id):
        return img_id.upper() in IMAGES

    def pick(self, *ids):
        """First image id that has been uploaded; falls back to the first id (placeholder)."""
        for i in ids:
            if i.upper() in IMAGES:
                return i
        return ids[0]

    def figure(self, img_id, caption=None, alt=None, cls="", eager=False, link=True, show_caption=True, swap=True, note=None):
        if isinstance(img_id, (list, tuple)):  # (new picture, current picture): the new one shows once it is saved
            img_id = self.pick(*img_id)
        img_id = self.swap(img_id.upper()) if swap else img_id.upper()
        alt = alt or caption or img_id
        cap = f"<figcaption>{caption}</figcaption>" if caption and show_caption else ""
        if img_id in IMAGES:
            m = IMAGES[img_id]
            loading = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
            cut = img_id in CUT                     # the cut-out on the page, the full original in the lightbox
            tag = (f'<img src="{self.img_src(img_id, "cut" if cut else "thumb", swap=False)}" alt="{esc(alt)}" width="{m["tw"]}" '
                   f'height="{m["th"]}" {loading}{' class="cut"' if cut else ""}>')
            if link:
                tag = (f'<a class="lb" href="{self.img_src(img_id, "full", swap=False)}" '
                       f'data-caption="{esc(caption or "")}">{tag}</a>')
            return f'<figure class="fig {cls}">{tag}{cap}</figure>'
        return (
            f'<figure class="fig ph {cls}"><div class="ph-box" role="img" aria-label="{esc(alt)}">'
            f'<span class="ph-id">{img_id}</span><span class="ph-note">{note or self.ui("image_coming")}</span></div>{cap}</figure>'
        )

    def gallery(self, items, cls=""):
        # a picture not made yet is left out of a gallery rather than shown as an empty box among finished art;
        # the Concept Art pages, which show what is still to come on purpose, build their own grids
        items = [(self.pick(*i) if isinstance(i, (list, tuple)) else i, c) for i, c in items]
        made = [(i, c) for i, c in items if self.swap(i.upper()) in IMAGES]
        shown = made or items
        figs = "".join(self.figure(i, c) for i, c in shown)
        cols = re.search(r"\bgallery-([234])\b", cls)
        if cols and len(shown) < int(cols.group(1)):
            # fewer pictures than columns: use as many columns as there are pictures, so no hole is left
            cls = cls.replace(cols.group(0), f"gallery-{max(len(shown), 2)}")
        return f'<div class="gallery {cls}">{figs}</div>'

    def bg(self, img_id):
        img_id = self.swap(img_id.upper())
        if img_id in IMAGES:
            return f"background-image:url('{self.img_src(img_id, 'full')}')"
        return ""


# ---------------------------------------------------------------- nav
def nav_html(ctx):
    current = ctx.path

    def contains(node):
        label, path, kids = node
        return path == current or any(contains(k) for k in kids)

    def item(node, level, idx):
        label, path, kids = node
        label = tr(label, ctx.lang)
        active = " is-active" if contains(node) else ""
        cur = ' aria-current="page"' if path == current else ""
        if not kids:
            return f'<li class="nav-item{active}"><a href="{ctx.url(path)}"{cur}>{esc(label)}</a></li>'
        sub_id = f"sub-{level}-{idx}-{zlib.crc32(label.encode()) % 99999}"
        sub = "".join(item(k, level + 1, i) for i, k in enumerate(kids))
        return (
            f'<li class="nav-item has-sub level-{level}{active}">'
            f'<div class="nav-row"><a href="{ctx.url(path)}"{cur}>{esc(label)}</a>'
            f'<button class="sub-toggle" aria-expanded="false" aria-controls="{sub_id}" '
            f'aria-label="{esc(ctx.ui('show_pages', label))}"><span class="chev" aria-hidden="true"></span></button></div>'
            f'<ul class="sub" id="{sub_id}">{sub}</ul></li>'
        )

    items = "".join(item(n, 0, i) for i, n in enumerate(NAV))
    logo = (
        f'<img src="{ctx.img_src("LOGO", "thumb")}" alt="{esc(SITE_TITLE)}" class="brand-logo">'
        if "LOGO" in IMAGES
        else f'<span class="brand-text">{esc(SITE_TITLE)}</span>'
    )
    langs = "".join(
        f'<a href="{ctx.lang_url(l)}" hreflang="{l}" lang="{l}" class="lang-link{" is-current" if l == ctx.lang else ""}"'
        f'{" aria-current=\"true\"" if l == ctx.lang else ""} title="{name}">{flag}<span class="sr">{name}</span></a>'
        for l, name, flag in (("en", "English", FLAG_US), ("de", "Deutsch", FLAG_DE)))
    return f"""
<header class="site-header">
  <div class="bar">
    <a class="brand" href="{ctx.url('index.html')}">{logo}</a>
    <button class="menu-toggle" aria-expanded="false" aria-controls="main-nav">
      <span class="burger" aria-hidden="true"></span><span class="menu-label">{ctx.ui("menu")}</span></button>
    <nav id="main-nav" class="main-nav" aria-label="Main"><ul class="nav-list">{items}</ul></nav>
    <div class="lang-switch" role="group" aria-label="{ctx.ui("lang_label")}">{langs}</div>
  </div>
</header>"""


def pager(ctx):
    paths = all_paths()
    idx = [p for p, _ in paths].index(ctx.path) if ctx.path in [p for p, _ in paths] else -1
    if idx < 0:
        return ""
    prev_ = paths[idx - 1] if idx > 0 else None
    next_ = paths[idx + 1] if idx + 1 < len(paths) else None
    a = (f'<a class="prev" href="{ctx.url(prev_[0])}"><small>{ctx.ui("prev")}</small>{esc(tr(prev_[1][-1], ctx.lang))}</a>'
         if prev_ else "<span></span>")
    b = (f'<a class="next" href="{ctx.url(next_[0])}"><small>{ctx.ui("next")}</small>{esc(tr(next_[1][-1], ctx.lang))}</a>'
         if next_ else "<span></span>")
    return f'<nav class="pager" aria-label="Page">{a}{b}</nav>'


def footer(ctx):
    return f"""
<footer class="site-footer">
  <div class="wrap foot">
    <div>
      <p class="foot-title">{esc(SITE_TITLE)}</p>
      <p>{esc(ctx.ui("foot_by", AUTHOR))}</p>
    </div>
    <p class="foot-note">{ctx.ui("foot_note")} {ctx.ui("names_note")}<br>
    © {YEAR} {esc(COPYRIGHT)}. {ctx.ui("rights")}<br>
    {ctx.ui("trademark")}</p>
  </div>
</footer>"""


def section_of(ctx):
    """The top-level nav node whose pages include this one, when that section has more than one page."""
    for label, path, kids in NAV:
        if len(kids) > 1 and any(k[1] == ctx.path for k in kids):
            return label, path, kids
    return None


# short names for the tab strip, where the full page titles would not fit in one row
TAB_SHORT = {
    "concept/index.html": ("Overview", "Überblick"), "concept/heroes.html": ("Heroes", "Helden"),
    "concept/people.html": ("People", "Leute"), "concept/creatures.html": ("Creatures", "Kreaturen"),
    "concept/buildings.html": ("Buildings", "Gebäude"), "concept/props.html": ("Props", "Requisiten"),
    "concept/wolfwood.html": ("Wolfwood", "Wolfwood"),
    "concept/gear.html": ("Gear", "Ausrüstung"),
    "game/index.html": ("Overview", "Überblick"), "journey/index.html": ("Portal to Watchtower", "Portal zur Warte"),
}


def section_tabs(ctx):
    """Every page of the current section as a row of tabs under the page head. It sticks under the header while
    scrolling, so the other pages of a section are always in view, not only in the pager at the bottom."""
    sec = section_of(ctx)
    if not sec:
        return ""
    label, path, kids = sec
    name = tr(label, ctx.lang)
    tabs = "".join(
        f'<li><a href="{ctx.url(p)}"{" aria-current=\"page\"" if p == ctx.path else ""}>{esc(tr(TAB_SHORT.get(p, l), ctx.lang))}</a></li>'
        for l, p, _ in kids)
    pos = [k[1] for k in kids].index(ctx.path) + 1
    count = ctx.t(f"Page {pos} of {len(kids)}", f"Seite {pos} von {len(kids)}")
    return (f'<nav class="section-tabs" aria-label="{esc(name)}"><div class="wrap st-inner">'
            f'<a class="st-name" href="{ctx.url(path)}">{esc(name)}</a>'
            f'<ol class="st-list">{tabs}</ol><span class="st-count">{count}</span></div></nav>')


def crumbs(ctx, trail):
    # pages in a section get the tab strip instead, which names the section and shows where you are in it
    if ctx.path == "index.html" or len(trail) < 2 or section_of(ctx):
        return ""
    parts = [f'<a href="{ctx.url("index.html")}">{ctx.ui("home")}</a>'] + [esc(tr(t, ctx.lang)) for t in trail[:-1]]
    return f'<p class="crumbs">{" / ".join(parts)}</p>'


# Where a page banner's wide strip sits in its picture, for pictures whose people would lose their heads in a centred crop.
BANNER_FOCUS = {"GAME-BANNER": "center 22%", "JOBS-BANNER": "center 30%", "TOWNLIFE-BANNER": "center 22%", "PEOPLE-BANNER": "center 18%", "CREATURES-BANNER": "center 35%", "JOURNEY-BANNER": "center 45%", "WORLD-BANNER": "center 30%", "HAYN-BANNER": "center 35%", "ALPHA-2": "center 0%", "CO-02": "center 55%", "SD-01": "center 30%", "SD-03": "center 25%"}


def banner_focus(ctx, img_id):
    pos = BANNER_FOCUS.get(ctx.swap(img_id.upper()))
    return f";background-position:{pos}" if pos else ""


def first_uploaded(ids):
    """A page's banner/og may be one image id or a list of candidates; use the first one uploaded.
    A single id is returned as-is even when missing, so existing pages behave exactly as before."""
    if isinstance(ids, (list, tuple)):
        return next((i for i in ids if i.upper() in IMAGES), None)
    return ids


def page_shell(ctx, page, trail):
    L = ctx.lang
    title = tr(page["title"], L)
    full_title = SITE_TITLE if ctx.path == "index.html" else f"{title} · {SITE_TITLE}"
    desc = tr(page.get("description", UI["tagline"]), L)
    og = first_uploaded(page.get("og", "KA-01")) or ""
    og_tag = (f'<meta property="og:image" content="{ctx.img_src(og.upper(), "full")}">'
              if og.upper() in IMAGES else "")
    body = page["body"](ctx)
    header_block = ""
    if not page.get("custom_header"):
        kicker = f'<p class="kicker">{esc(tr(page["kicker"], L))}</p>' if page.get("kicker") else ""
        sec = section_of(ctx)
        if sec and page.get("kicker"):
            # the tab strip names the section and the page, so a kicker repeating either says nothing new
            k = tr(page["kicker"], L).lower()
            names = {tr(sec[0], L).lower()} | {tr(l, L).lower() for l, p, _ in sec[2] if p == ctx.path}
            if k in names:
                kicker = ""
        lede = f'<p class="lede">{tr(page["lede"], L)}</p>' if page.get("lede") else ""
        bgimg = first_uploaded(page.get("banner"))
        if page.get("banner_full") and bgimg and ctx.has(bgimg):
            # whole picture, never cropped; the heading sits over its lower fade
            m = IMAGES[ctx.swap(bgimg.upper())]
            header_block = f"""
<section class="page-head page-head-art">
  <div class="page-head-frame"><img src="{ctx.img_src(bgimg.upper(), 'full')}" alt="" width="{m['w']}" height="{m['h']}" fetchpriority="high"></div>
  <div class="wrap page-head-text">{crumbs(ctx, trail)}{kicker}<h1>{esc(title)}</h1>{lede}</div>
</section>"""
        else:
            style = f' style="{ctx.bg(bgimg)}{banner_focus(ctx, bgimg)}"' if bgimg and ctx.has(bgimg) else ""
            cls = " has-bg" if style else ""
            header_block = f"""
<section class="page-head{cls}"{style}><div class="wrap">
  {crumbs(ctx, trail)}{kicker}<h1>{esc(title)}</h1>{lede}
</div></section>"""
    return f"""<!doctype html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{'de_DE' if L == 'de' else 'en_US'}">
<link rel="alternate" hreflang="en" href="{ctx.lang_url('en')}">
<link rel="alternate" hreflang="de" href="{ctx.lang_url('de')}">
{og_tag}
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#12131E">
<link rel="icon" href="{ctx.asset('favicon.svg')}" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Alegreya:ital,wght@0,400;0,500;0,700;1,400;1,500&family=Marcellus&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{ctx.asset('assets/css/site.css')}">
</head>
<body class="page-{ctx.path.replace('/', '-').replace('.html', '')}">
<a class="skip" href="#main">{ctx.ui("skip")}</a>
{nav_html(ctx)}
<main id="main">
{header_block}
{section_tabs(ctx) if not page.get("custom_header") else ""}
{body}
<div class="wrap">{pager(ctx) if not page.get("no_pager") else ""}</div>
</main>
{footer(ctx)}
<div class="lightbox" hidden><button class="lb-close" aria-label="{ctx.ui('close')}">×</button>
<button class="lb-prev" aria-label="{ctx.ui('prev_img')}">‹</button><button class="lb-next" aria-label="{ctx.ui('next_img')}">›</button>
<figure><img alt=""><figcaption></figcaption></figure></div>
<script src="{ctx.asset('assets/js/site.js')}" defer></script>
</body>
</html>"""


# ---------------------------------------------------------------- pages
def load_pages():
    pages = {}
    for f in sorted((HERE / "pages").glob("*.py")):
        spec = importlib.util.spec_from_file_location(f.stem, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        pages.update(getattr(mod, "PAGES", {}))
    return pages


def stub(title):
    def body(ctx):
        return (f'<section class="wrap section"><div class="stub"><p class="kicker">{ctx.ui("stub_prep")}</p>'
                f'<h2>{esc(tr(title, ctx.lang))}</h2><p>{ctx.ui("stub_text")}</p></div></section>')
    return dict(title=title, body=body, kicker=UI["stub_kicker"])


def favicon_svg():
    """A timber watchtower under a blue glyph star, on forest-dark."""
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
            '<rect width="64" height="64" rx="12" fill="#0F1714"/>'
            '<path d="M32 9 L45 22 H19 Z" fill="#E2A63E"/>'
            '<path d="M22 22h20v8H22z M24 30h4v24h-4z M36 30h4v24h-4z M24 38l16 8v3L24 41z M40 38L24 46v3l16-8z" fill="#F1E9D8"/>'
            '<path d="M14 54h36" stroke="#F1E9D8" stroke-width="3" stroke-linecap="round"/>'
            '<circle cx="32" cy="16.5" r="2.2" fill="#8FD3EA"/></svg>')


MOVED = {"world/timberwatch.html": "world/hayn.html", "world/three-oaks.html": "world/hayn.html", "game/village-life.html": "game/town-life.html",
         "devlog/bootcamp.html": "devlog/gameplay.html"}


def main():
    process_images()
    make_cutouts()
    pages = load_pages()
    for d in ("css", "js", "media"):
        dst = OUT / "assets" / d
        dst.mkdir(parents=True, exist_ok=True)
        for f in (HERE / "static" / d).glob("*"):
            shutil.copy2(f, dst / f.name)
    (OUT / "favicon.svg").write_text(favicon_svg())
    (OUT / ".nojekyll").write_text("")
    built = 0
    for lang in LANGS:
        for path, trail in all_paths():
            page = pages.get(path) or stub(trail[-1])
            ctx = Ctx(path, lang)
            target = OUT / ctx.out_path
            target.parent.mkdir(parents=True, exist_ok=True)
            html_out = page_shell(ctx, page, trail)
            if lang == "de":
                # German names (the user's choice, 2026-11-08): the forest Three-Oaks is the Dreieich, the Wolfwood the Wolfsforst.
                html_out = html_out.replace("Three-Oaks", "Dreieich").replace("Wolfwoods", "Wolfsforsts").replace("Wolfwood", "Wolfsforst")
                # English writes "Sachsenhausen Watchtower" (decided 2026-12-10, no German words on the English pages); German says Sachsenhäuser Warte
                html_out = html_out.replace("Sachsenhausen Watchtower", "Sachsenhäuser Warte")
            target.write_text(html_out, encoding="utf-8")
            built += 1
    # Pages that moved when Timberwatch became Three-Oaks and then Hayn: the old addresses forward, so shared links keep working.
    for old, new in MOVED.items():
        for lang in LANGS:
            target = OUT / (PREFIX[lang] + old)
            target.parent.mkdir(parents=True, exist_ok=True)
            href = new.split("/")[-1]
            target.write_text(f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{esc(SITE_TITLE)}</title>'
                              f'<script>location.replace("{href}" + location.hash)</script>'
                              f'<meta http-equiv="refresh" content="0; url={href}"><link rel="canonical" href="{href}"></head>'
                              f'<body><a href="{href}">{href}</a></body></html>', encoding="utf-8")
    print(f"Built {built} pages, {len(IMAGES)} images -> {OUT}")


if __name__ == "__main__":
    main()
