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
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from off_site import off_site  # noqa: E402
from held_for_release import held  # noqa: E402
from site_map import MENU, NAV, PAGE_PIC, all_paths  # noqa: E402

OUT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parent
ORIGINALS = HERE / "images" / "originals"
# Character images and the concept sheets are published too (the Concept Art pages). originals come last, so they win on a shared id.
# The Modern Anime pictures (December 2026) carry the same ids as the pictures they replace and win over everything else;
# the old sources stay where they are.
MODERN = HERE.parent / "_Docs" / "ModernAnime" / "site" / "originals"
MODERN_SHEETS = [HERE.parent / "_Docs" / "ModernAnime" / "sheets" / d for d in ("animals", "creatures", "people", "players", "plants", "props", "buildings")]
MAIN_CAST = ("ROLAND", "JOST", "BRON", "HAGEN", "MIRA", "ELWYN", "HERMANN", "ELFRIEDE", "CLOTILDE", "LYVARA", "LENI", "THEODOR", "PHILIPPA", "RUNA", "NIVRI", "SAELIN",
             "LIORA", "OSRIC", "RUSK")
# drawn before the grown-up look was settled (2026-12-23): toy-like, waiting for a new version
HELD_BACK = ("NEW-G39-1",)
# pictures still in the bright first anime look, calmed down on the page; empty since the last houses were redrawn (25 Dec 2026)
TOO_BRIGHT = set()
# people whose sheets wait for a decision; empty since Keeper Ambrose got his new picture (24 Dec 2026)
UNDECIDED = ()


def modern_sheet_wanted(src):
    """The front pages show faces; the Concept Art pages show every hero and creature sheet, one view sheet per townsperson, and the
    expressions of the main cast. The other 200 sheets stay in _Docs, or the repository would double in size."""
    name = src.parent.name
    if name in UNDECIDED or src.stem.upper() in HELD_BACK:
        return False
    if src.parent.parent.name != "people":
        return True
    return src.stem.endswith("_turnaround") or (name in MAIN_CAST and src.stem.endswith("_expressions"))


SOURCES = [HERE / "images" / "characters", HERE / "images" / "sheets", ORIGINALS] + MODERN_SHEETS + [MODERN]
PRIVATE_SHEETS = HERE / "images" / "sheets" / "materials"  # material and texture library: private, never built
# the modular kit and the historical pieces left the site on 2026-12-09 ("they do not fit it"): no web copies
OFF_SITE_SHEETS = [HERE / "images" / "sheets" / "kit", HERE / "images" / "sheets" / "historical"]
IMG_OUT = OUT / "assets" / "img"

SITE_TITLE = "Destiny of Valendhar"
SITE_TAGLINE = "Three friends, one piece of amber, and a hill that should have stayed shut."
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
    from cutout_props import cutout_props as _cutout_props, PROPS as CUT_PROPS  # noqa: E402  (prop sheets on perfectly even paper)
    CUT_PROPS_TIME = (HERE.parent / "_Docs" / "Tools" / "cutout_props.py").stat().st_mtime
    CUT_PROPS = CUT_PROPS + ("OBJ-O04", "OBJ-O05", "OBJ-O06", "OBJ-O07")   # drawn on the same even paper
except ImportError:
    _cutout, CUT_PROPS, CUT_PROPS_TIME = None, (), 0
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
    "next_page": ("Next page", "Nächste Seite"),
    "found": ("You have found {n} of {total} places in Valendhar.", "Du hast {n} von {total} Orten in Valendhar gefunden."),
    "found_next": ("Not yet visited:", "Noch nicht besucht:"),
    "found_all": ("You have seen every page. Thank you for travelling with us.", "Du hast jede Seite gesehen. Danke, dass du mit uns gereist bist."),
    "found_label": ("Places found", "Gefundene Orte"),
    "found_ask": ("Valendhar has {total} places to find. Shall I count yours?", "In Valendhar gibt es {total} Orte zu finden. Soll ich deine zählen?"),
    "found_ask_note": ("The list stays in your browser and is not sent to anyone.", "Die Liste bleibt in deinem Browser und wird an niemanden gesendet."),
    "found_start": ("Count my places", "Meine Orte zählen"),
    "found_stop": ("Stop counting and delete the list", "Nicht mehr zählen und Liste löschen"),
    "prev_page": ("Previous page: {}", "Vorherige Seite: {}"),
    "start_over": ("Back to the front page", "Zurück zur Startseite"),
    "sound": ("Sound", "Ton"),
    "sound_on": ("Turn the music on", "Musik einschalten"),
    "sound_off": ("Turn the music off", "Musik ausschalten"),
    "top": ("Back to the top", "Zurück nach oben"),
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
    "tagline": ("Three friends, one piece of amber, and a hill that should have stayed shut.",
                "Drei Freunde, ein Stück Bernstein und ein Hügel, der besser zu geblieben wäre."),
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
    return med.mean() > 165 and (med.max() - med.min()) < 40 and near > .6


# a cut-out older than the cut-out tool itself is remade, so a better method reaches every picture
CUT_TOOL_TIME = (HERE.parent / "_Docs" / "Tools" / "cutout.py").stat().st_mtime if (HERE.parent / "_Docs" / "Tools" / "cutout.py").exists() else 0


# pictures whose pale parts are the colour of the paper: these stay on their paper, a cut-out would eat into the wings
ON_PAPER = {"SIGN-Z01", "SIGN-Z02", "SIGN-ILLYRON", "SIGN-FIVE", "SIGN-HOST", "SIGN-VIGIL", "SIGN-AMBER", "SIGN-CORTONA", "SIGN-ELLYRVALD"}   # the Host's black banner would vanish on a dark page
# older prop sheets on another paper: the usual cut-out suits them better than the one for the new prop sheets
OLD_PAPER = {"DK-01", "DK-01B", "DK-03", "DK-07", "EX-29", "IN-18", "IN-21"}
# small enclosed spots here are teeth and flour, not gaps: they are put back after the cut
KEEP_SPOTS = {"CH-JOST-FULL", "NP-11"}


def _fill_spots(src_png, cut_png, biggest=260):
    """Put back every enclosed hole of up to `biggest` pixels, with the picture's own colour."""
    import numpy as np
    from cutout import components
    a, c = np.asarray(Image.open(src_png).convert("RGB")), np.asarray(Image.open(cut_png).convert("RGBA")).copy()
    clear = c[..., 3] < 250
    spots = clear & ~components(clear, biggest + 1)
    c[spots] = np.dstack([a, np.full(a.shape[:2], 255, "uint8")])[spots]
    Image.fromarray(c).save(cut_png)


def _cut_one(job):
    """One cut-out, in a worker. The Modern Anime sheets stand on a perfectly even background, so a small tolerance is enough and
    pale hair and cream cloth stay whole; they get no floor shadow, because the figures stand free in their panels."""
    src, dst, modern = job
    base = dst[:-5]
    name = Path(base).name.upper()
    if modern and name.startswith(CUT_PROPS) and name not in OLD_PAPER:                               # white linen, eggs and flour stay whole, gaps open
        _cutout_props(src, base + "_out.png", THUMB_MAX, name)
        Image.open(base + "_out.png").save(dst, "WEBP", quality=82, method=6)
        os.remove(base + "_out.png")
        stamp(dst)
        return
    with Image.open(src) as im:
        im = im.convert("RGB")
        im.thumbnail((THUMB_MAX, THUMB_MAX), Image.LANCZOS)
        im.save(base + "_in.png")
    if modern:
        _cutout(base + "_in.png", base + "_out.png", tol=7, band=9)
        if Path(base).name.upper() in KEEP_SPOTS:
            _fill_spots(base + "_in.png", base + "_out.png")
    else:
        _cutout(base + "_in.png", base + "_out.png", shadow=True)
    Image.open(base + "_out.png").save(dst, "WEBP", quality=82, method=6)
    os.remove(base + "_in.png"); os.remove(base + "_out.png")
    if "FACE-" not in base:
        stamp(dst)


def make_cutouts():
    """A transparent thumbnail for every picture on a plain light background (user, 2026-11-19): the pages show the cut-out on the
    site's own dusk stage, so sheets, portraits and props look alike; the lightbox still opens the full original with its
    background. Made from the source at thumbnail size (about 5 s each) and only when the source is newer than the cut-out."""
    if not _cutout:
        return
    out = IMG_OUT / "cut"
    out.mkdir(parents=True, exist_ok=True)
    todo = []
    for img_id in sorted(IMAGES):
        thumb, src = IMG_OUT / "thumb" / f"{img_id}.webp", SRC.get(img_id)
        if img_id.startswith(("LOGO", "TITLE")) or (img_id.endswith("-CUT") and not (src and MODERN in src.parents)):
            continue                                                        # the old -CUT pictures are transparent already, the new ones are not
        dst = out / f"{img_id}.webp"
        if img_id in ON_PAPER:
            continue
        if held(img_id) and img_id in PUBLISHED and dst.exists():           # the live cut-out stays while its new picture waits
            CUT.add(img_id)
            continue
        if not src or not thumb.exists() or any(d in src.parents for d in MODERN_SHEETS):
            continue                                                        # the new sheets keep their warm paper, it suits the bright pages
        tool = CUT_PROPS_TIME if MODERN in src.parents and img_id.startswith(CUT_PROPS) and img_id not in OLD_PAPER else CUT_TOOL_TIME
        if dst.exists() and dst.stat().st_size > 0 and dst.stat().st_mtime >= max(src.stat().st_mtime, tool):
            CUT.add(img_id)
            continue
        figure = MODERN in src.parents and img_id.startswith(("PORTRAIT-", "CH-", "FULL_", "PC-", "NP-"))   # always on plain paper, even when the figure fills the frame
        if not figure and not plain_light_border(thumb):
            dst.unlink(missing_ok=True)
            continue
        todo.append((str(src), str(dst), MODERN in src.parents))
        CUT.add(img_id)
    if todo:
        with ProcessPoolExecutor(4) as pool:                               # about 3 s a picture, four at a time
            list(pool.map(_cut_one, todo))
    made = len(todo)
    for old in out.glob("*.webp"):                                         # a picture that was removed or is no longer plain
        if old.stem.upper() not in CUT:
            old.unlink()
    print(f"cut-outs: {len(CUT)} ({made} new)")


def watermark_images():
    import json as _json
    done = set(_json.loads(WM_LIST.read_text(encoding="utf-8"))) if WM_LIST.exists() else set()
    changed, todo = set(), []
    for full in sorted((IMG_OUT / "full").glob("*.webp")):
        img_id = full.stem.upper()
        thumb = IMG_OUT / "thumb" / full.name
        if img_id in done or img_id == "TITLE-LOGO" or img_id.startswith(("LOGO", "FACE-", "OLD-")):   # the logo already is the name (user, 2026-12-23); the small faces are too small for a mark
            continue
        with Image.open(full) as f:
            if max(f.size) < 300:
                continue
        todo.append((str(full), str(thumb)))
        done.add(img_id); changed.add(img_id)
    _spread(_stamp_job, todo)
    if changed or not WM_LIST.exists():
        WM_LIST.write_text(_json.dumps(sorted(done), indent=0) + "\n", encoding="utf-8")
    return changed


# ---------------------------------------------------------------- images
def _spread(work, jobs):
    """A few jobs run here, many are shared by four processes."""
    if len(jobs) < 6:
        return [work(j) for j in jobs]
    with ProcessPoolExecutor(4) as pool:
        return list(pool.map(work, jobs, chunksize=2))


def _web_copy(job):
    """One picture without cut-out: the full and the small web copy. Written under a temporary name, so a stopped build leaves no half file."""
    img_id, src, full, thumb, quality = job
    size = {}
    with Image.open(src) as im:
        im.load()
        im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB")
    for dst, cap, q, keys in ((thumb, THUMB_MAX, 80, ("tw", "th")), (full, FULL_MAX, quality, ("w", "h"))):
        c = im.copy()
        c.thumbnail((cap, cap), Image.LANCZOS)
        c.save(dst + ".part", "WEBP", quality=q, method=6)
        os.replace(dst + ".part", dst)
        size.update(zip(keys, c.size))
    return img_id, size


def _stamp_job(job):
    full, thumb = job
    stamp(full, cap=FULL_MAX)
    if os.path.exists(thumb):
        stamp(thumb)


def _published():
    """The web copies already on the live site (in the last commit), for held(): those stay, new ones do not appear."""
    import subprocess
    try:
        out = subprocess.run(["git", "ls-files", "assets/img/full"], cwd=HERE.parent, capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return set()
    return {Path(x).stem.upper() for x in out.split()}


PUBLISHED = set()


def process_images():
    if held("X") or os.environ.get("VD_PUBLISH_HOLD") == "1":
        PUBLISHED.update(_published())
    (IMG_OUT / "full").mkdir(parents=True, exist_ok=True)
    (IMG_OUT / "thumb").mkdir(parents=True, exist_ok=True)
    # One source per image id: a later folder in SOURCES wins, so the transparent web copies in originals (made by
    # _Docs/Tools/cutout.py) replace the portraits of the same name in characters.
    chosen = {}
    for src in [f for d in SOURCES for f in sorted(d.rglob("*"))]:
        if PRIVATE_SHEETS in src.parents or (HERE / "images" / "sheets" / "cc5") in src.parents or any(d in src.parents for d in OFF_SITE_SHEETS):
            continue  # the CC5 base-body templates are working references for the prompts, not site pictures  # the material library stays off the site (2026-11-11): no web copy, so nothing is published
        if any(d in src.parents for d in MODERN_SHEETS) and not modern_sheet_wanted(src):
            continue
        if (src.stem.startswith("FACE-") and src.stem[5:] in UNDECIDED) or off_site(src.stem) or held(src.stem.strip()):
            continue   # held(): only while publishing, a picture not yet released keeps its live web copy or none
        if src.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp"):
            chosen[src.stem.strip().upper()] = src  # a stray space before the extension happens when saving
    jobs = []
    for img_id, src in chosen.items():
        full = IMG_OUT / "full" / f"{img_id}.webp"
        thumb = IMG_OUT / "thumb" / f"{img_id}.webp"
        is_logo = img_id.startswith("LOGO")
        if full.exists() and thumb.exists() and full.stat().st_mtime >= src.stat().st_mtime:   # nothing new: only the sizes are needed
            with Image.open(full) as f, Image.open(thumb) as t:
                IMAGES[img_id] = dict(w=f.size[0], h=f.size[1], tw=t.size[0], th=t.size[1])
            continue
        if not (_cutout and img_id.startswith(CUT_OUT)) and not (full.exists() and full.stat().st_mtime >= src.stat().st_mtime):
            WM_REBUILT.add(img_id)
            jobs.append((img_id, str(src), str(full), str(thumb), 88 if is_logo else 82))
            continue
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
    for img_id, sizes in _spread(_web_copy, jobs):
        IMAGES[img_id] = sizes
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
        if img_id in HELD_BACK or off_site(img_id) or (held(img_id) and img_id not in PUBLISHED):
            continue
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
                   f'height="{m["th"]}" {loading}{(' class="' + " ".join(["cut"] * cut + ["calm"] * (img_id in TOO_BRIGHT)) + '"') if cut or img_id in TOO_BRIGHT else ""}>')
            if link:
                tag = (f'<a class="lb" href="{self.img_src(img_id, "full", swap=False)}" '
                       f'data-caption="{esc(caption or "")}">{tag}</a>')
            shape = " is-tall" if m["th"] > m["tw"] * 1.05 else " is-wide" if m["tw"] > m["th"] * 1.6 else ""   # lets a frame show the whole picture
            return f'<figure class="fig {cls}{shape}">{tag}{cap}</figure>'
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
def page_pic(ctx, path):
    """The small picture that stands for a page (menu panel, link to the next page)."""
    pic = first_uploaded(PAGE_PIC.get(path, []))
    return ctx.img_src(pic, "thumb") if pic else ""


def nav_html(ctx):
    current = ctx.path
    sections = {label[0]: (label, path, kids) for label, path, kids in NAV}

    def card(label, path):
        cur = ' aria-current="page"' if path == current else ""
        pic = page_pic(ctx, path)
        img = f'<img src="{pic}" alt="" loading="lazy" decoding="async">' if pic else ""
        return f'<li><a href="{ctx.url(path)}" data-place="{path}"{cur}><span class="m-pic">{img}</span><span class="m-name">{esc(tr(label, ctx.lang))}</span></a></li>'

    items = f'<li class="nav-item nav-home"><a href="{ctx.url("index.html")}"{" aria-current=\"page\"" if current == "index.html" else ""}>{ctx.ui("home")}</a></li>'
    for i, (label, path, groups) in enumerate(MENU):
        name, inner, inside = tr(label, ctx.lang), "", False
        if not groups:
            cur = ' aria-current="page"' if path == current else ""
            items += f'<li class="nav-item{" is-active" if path == current else ""}"><a href="{ctx.url(path)}"{cur}>{esc(name)}</a></li>'
            continue
        for head, sec in groups:
            kids = sections[sec][2]
            pages = [(l, p) for l, p, _ in kids]
            inside = inside or any(p == current for _, p in pages)
            h = f'<p class="m-head">{esc(tr(head, ctx.lang))}</p>' if head else ""
            inner += f'<div class="m-group">{h}<ul class="m-list">{"".join(card(l, p) for l, p in pages)}</ul></div>'
        items += (
            f'<li class="nav-item has-sub{" is-active" if inside else ""}">'
            f'<div class="nav-row"><a href="{ctx.url(path)}">{esc(name)}</a>'
            f'<button class="sub-toggle" aria-expanded="false" aria-controls="sub-{i}" '
            f'aria-label="{esc(ctx.ui("show_pages", name))}"><span class="chev" aria-hidden="true"></span></button></div>'
            f'<div class="sub" id="sub-{i}"><div class="sub-in">{inner}</div></div></li>'
        )
    langs = "".join(
        f'<a href="{ctx.lang_url(l)}" hreflang="{l}" lang="{l}" class="lang-link{" is-current" if l == ctx.lang else ""}"'
        f'{" aria-current=\"true\"" if l == ctx.lang else ""} title="{name}">{flag}<span class="sr">{name}</span></a>'
        for l, name, flag in (("en", "English", FLAG_US), ("de", "Deutsch", FLAG_DE)))
    return f"""
<header class="site-header">
  <div class="bar">
    <a class="brand" href="{ctx.url('index.html')}">{esc(SITE_TITLE)}</a>
    <button class="menu-toggle" aria-expanded="false" aria-controls="main-nav">
      <span class="burger" aria-hidden="true"></span><span class="menu-label">{ctx.ui("menu")}</span></button>
    <nav id="main-nav" class="main-nav" aria-label="Main"><ul class="nav-list">{items}</ul></nav>
    <button class="sound-toggle" type="button" aria-pressed="false" aria-label="{ctx.ui("sound_on")}" data-on="{ctx.ui("sound_on")}" data-off="{ctx.ui("sound_off")}" data-src="{ctx.asset('assets/media/theme-the-crown.mp3')}" title="{ctx.ui("sound_on")}">
      <svg viewBox="0 0 24 24" aria-hidden="true"><path class="s-body" d="M4 9.5v5h3.5L12 18.5v-13L7.5 9.5z"/><path class="s-wave" d="M15 9.2a4 4 0 0 1 0 5.6M17.6 6.6a7.6 7.6 0 0 1 0 10.8"/><path class="s-mute" d="M15.5 9.5l5 5M20.5 9.5l-5 5"/></svg></button>
    <div class="lang-switch" role="group" aria-label="{ctx.ui("lang_label")}">{langs}</div>
  </div>
</header>"""


def wood_edge():
    """The dark line of spruces that closes a picture; fireflies are drawn over it by site.js."""
    return '<div class="wood" aria-hidden="true"></div>'


def pager(ctx):
    """The way on: the next page as a large picture. Following it from page to page leads through the whole site."""
    paths = all_paths()
    names = [p for p, _ in paths]
    if ctx.path not in names:
        return ""
    idx = names.index(ctx.path)
    prev_ = paths[idx - 1] if idx > 0 else None
    last = idx + 1 >= len(paths)
    n_path, n_trail = paths[0] if last else paths[idx + 1]
    n_name = esc(ctx.ui("start_over") if last else tr(n_trail[-1], ctx.lang))
    # a name that only makes sense inside its section ("Overview", "Latest") is given its section's name
    if not last and len(n_trail) > 1 and n_path.endswith("index.html"):
        n_name = esc(tr(n_trail[0], ctx.lang))
    pic = page_pic(ctx, n_path)
    back = (f'<p class="pager-prev wrap"><a href="{ctx.url(prev_[0])}">{esc(ctx.ui("prev_page", tr(prev_[1][-1], ctx.lang)))}</a></p>' if prev_ else "")
    # the strip is flatter than the banner, so the lamp keeper needs the top of her picture to keep her head
    focus = ' style="object-position:50% 5%"' if "/STORY-LAMPS." in pic else ""
    img = f'<img src="{pic.replace("/thumb/", "/full/")}" alt="" loading="lazy" decoding="async"{focus}>' if pic else ""
    return (f'{back}<nav class="onward" aria-label="{ctx.ui("next_page")}"><a href="{ctx.url(n_path)}">{img}'
            f'<span class="onward-text wrap"><span class="onward-label">{ctx.ui("next_page")}</span><span class="onward-name">{n_name}</span></span></a>{wood_edge()}</nav>')


def found_box(ctx):
    """Discovered places: once the visitor asks for it, their browser remembers which pages they opened (only there, nothing is sent).
    site.js fills in the count, lights one diamond per page found and names one page not yet visited."""
    places = all_paths()
    data = esc(json.dumps([[p, ctx.url(p), tr(trail[-1] if not (len(trail) > 1 and p.endswith("index.html")) else trail[0], ctx.lang)]
                           for p, trail in places], ensure_ascii=False))
    return (f'<div class="found wrap" hidden data-place="{ctx.path}" data-places="{data}" data-text="{esc(ctx.ui("found"))}" '
            f'data-next="{esc(ctx.ui("found_next"))}" data-all="{esc(ctx.ui("found_all"))}" '
            f'data-ask="{esc(ctx.ui("found_ask"))}" data-ask-note="{esc(ctx.ui("found_ask_note"))}" data-start="{esc(ctx.ui("found_start"))}" data-stop="{esc(ctx.ui("found_stop"))}">'
            f'<p class="found-text" aria-live="polite"></p><ol class="found-row" aria-label="{esc(ctx.ui("found_label"))}"></ol><button type="button" class="found-btn"></button></div>')


OUTSIDE_MENU = {}       # pages that only the footer links to (the Impressum): path -> title, filled in by main()


def legal_links(ctx):
    links = "".join(f' <a href="{ctx.url(p)}"{" aria-current=\"page\"" if p == ctx.path else ""}>{esc(tr(title, ctx.lang))}</a>' for p, title in OUTSIDE_MENU.items())
    return f'<br><span class="foot-legal">{links.strip()}</span>' if links else ""


def footer(ctx):
    return f"""
<footer class="site-footer">{found_box(ctx)}
  <div class="wrap foot">
    <div>
      <p class="foot-title">{esc(SITE_TITLE)}</p>
      <p>{esc(ctx.ui("foot_by", AUTHOR))}</p>
    </div>
    <p class="foot-note">{ctx.ui("foot_note")} {ctx.ui("names_note")}<br>
    © {YEAR} {esc(COPYRIGHT)}. {ctx.ui("rights")}<br>
    {ctx.ui("trademark")}{legal_links(ctx)}</p>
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
    "game/index.html": ("Overview", "Überblick"), "journey/index.html": ("Portal to Watchtower", "Portal zum Wachturm"),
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
BANNER_FOCUS = {"LAND-PORTAL": "center 18%", "TOMB-LAMPS": "center 30%", "STORY-LAMPS": "center 12%", "GAME-BANNER": "center 22%", "JOBS-BANNER": "center 30%", "TOWNLIFE-BANNER": "center 22%", "PEOPLE-BANNER": "center 18%", "CREATURES-BANNER": "center 35%", "JOURNEY-BANNER": "center 45%", "WORLD-BANNER": "center 30%", "HAYN-BANNER": "center 35%", "ALPHA-2": "center 0%", "CO-02": "center 55%", "SD-01": "center 30%", "SD-03": "center 25%"}


def first_uploaded(ids):
    """A page's banner/og may be one image id or a list of candidates; use the first one uploaded.
    A single id is returned as-is even when missing, so existing pages behave exactly as before."""
    if isinstance(ids, (list, tuple)):
        return next((i for i in ids if i.upper() in IMAGES), None)
    return ids


SITE_URL = "https://destinyofvalendhar.com/"


def share_picture(img_id):
    """The picture chats and social sites show for a shared link. They need a full web address, and not all of them read WebP."""
    src, dst = IMG_OUT / "full" / f"{img_id}.webp", IMG_OUT / "share" / f"{img_id}.jpg"
    if not src.exists():
        return ""
    if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime:
        dst.parent.mkdir(parents=True, exist_ok=True)
        with Image.open(src) as im:
            im = im.convert("RGB")
            im.thumbnail((1200, 1200), Image.LANCZOS)
            im.save(dst, "JPEG", quality=85, optimize=True, progressive=True)
    with Image.open(dst) as im:
        w, h = im.size
    return (f'<meta property="og:image" content="{SITE_URL}assets/img/share/{img_id}.jpg">\n<meta property="og:image:type" content="image/jpeg">\n'
            f'<meta property="og:image:width" content="{w}">\n<meta property="og:image:height" content="{h}">')


def page_shell(ctx, page, trail):
    L = ctx.lang
    title = tr(page["title"], L)
    full_title = SITE_TITLE if ctx.path == "index.html" else f"{title} · {SITE_TITLE}"
    desc = tr(page.get("description", UI["tagline"]), L)
    og = first_uploaded(page.get("og") or PAGE_PIC.get(ctx.path)) or first_uploaded(["KA-01"]) or ""
    og_tag = share_picture(ctx.swap(og.upper())) if og.upper() in IMAGES else ""
    page_url = SITE_URL + ("de/" if L == "de" else "") + ctx.path
    body = page["body"](ctx)
    night = bool(page.get("night"))   # the barrow, the den and the dead: the same page after dark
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
        text = f'<div class="wrap page-head-text">{crumbs(ctx, trail)}{kicker}<h1>{esc(title)}</h1>{lede}</div>'
        if bgimg and ctx.has(bgimg):
            # the picture is shown as it was painted; the title stands below it, at the edge of the wood
            swapped = ctx.swap(bgimg.upper())
            m = IMAGES[swapped]
            pos = BANNER_FOCUS.get(swapped)
            style = f' style="object-position:{pos}"' if pos else ""
            full_cls = " is-full" if page.get("banner_full") else ""
            header_block = f"""
<section class="page-head has-bg">
  <div class="page-banner{full_cls}"><img src="{ctx.img_src(bgimg.upper(), 'full')}" alt="" width="{m['w']}" height="{m['h']}" fetchpriority="high"{style}>{wood_edge()}</div>
  {text}
</section>"""
        else:
            header_block = f"""
<section class="page-head">{text}</section>"""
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
<meta property="og:site_name" content="{SITE_TITLE}">
<meta property="og:url" content="{page_url}">
<meta property="og:locale" content="{'de_DE' if L == 'de' else 'en_US'}">
<link rel="alternate" hreflang="en" href="{ctx.lang_url('en')}">
<link rel="alternate" hreflang="de" href="{ctx.lang_url('de')}">
{og_tag}
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{'#12152A' if night else '#171C2F'}">
<link rel="icon" href="{ctx.asset('assets/img/site/mark-v.png')}" type="image/png">
<link rel="preload" href="{ctx.asset('assets/fonts/marcellus-400-latin.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{ctx.asset('assets/fonts/alegreya-sans-400-latin.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{ctx.asset('assets/css/site.css')}">
</head>
<body class="page-{ctx.path.replace('/', '-').replace('.html', '')}{' is-night' if night else ''}">
<a class="skip" href="#main">{ctx.ui("skip")}</a>
{nav_html(ctx)}
<main id="main">
{header_block}
{section_tabs(ctx) if not page.get("custom_header") else ""}
{body}
{pager(ctx)}
</main>
{footer(ctx)}
<a class="to-top" href="#main" aria-label="{ctx.ui('top')}" title="{ctx.ui('top')}"><span class="chev" aria-hidden="true"></span></a>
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


MOVED = {"world/hayn.html": "world/elmara.html", "world/three-oaks.html": "world/elmara.html", "world/timberwatch.html": "world/elmara.html", "game/village-life.html": "game/town-life.html",
         # the DevLog left the site on 1 Jan 2027
         "devlog/index.html": "media/index.html", "devlog/greyboxing.html": "media/index.html", "devlog/dungeon.html": "media/index.html",
         "devlog/gameplay.html": "media/index.html", "devlog/ui.html": "media/index.html", "devlog/bootcamp.html": "media/index.html",
         # the sheets left the site on 27 Dec 2026
         "concept/heroes.html": "game/jobs.html", "concept/gear.html": "game/jobs.html", "concept/people.html": "characters/index.html",
         "concept/creatures.html": "characters/creatures.html", "concept/props.html": "art/landmarks.html",
         "art/index.html": "art/landmarks.html", "concept/index.html": "art/landmarks.html", "concept/buildings.html": "art/landmarks.html", "concept/wolfwood.html": "art/wolfwood.html",
         "world/plants.html": "world/wolfwood.html"}


def main():
    process_images()
    make_cutouts()
    pages = load_pages()
    OUTSIDE_MENU.update({p: v["title"] for p, v in pages.items() if v.get("outside_menu")})
    for d in ("css", "js", "media", "fonts"):      # the fonts lie on the site itself: nothing is loaded from Google
        dst = OUT / "assets" / d
        dst.mkdir(parents=True, exist_ok=True)
        for f in (HERE / "static" / d).glob("*"):
            shutil.copy2(f, dst / f.name)
    (IMG_OUT / "site").mkdir(parents=True, exist_ok=True)
    for f in (HERE / "static" / "img").glob("*"):                          # the V from the logo for the browser tab, the light in its crack
        shutil.copy2(f, IMG_OUT / "site" / f.name)
    (OUT / ".nojekyll").write_text("")
    built = 0
    for lang in LANGS:
        for path, trail in all_paths() + [(p, [title]) for p, title in OUTSIDE_MENU.items()]:
            page = pages.get(path) or stub(trail[-1])
            ctx = Ctx(path, lang)
            target = OUT / ctx.out_path
            target.parent.mkdir(parents=True, exist_ok=True)
            html_out = page_shell(ctx, page, trail)
            if lang == "de":
                # German names (the user's choice, 2026-11-08): the Wolfwood is the Wolfsforst.
                html_out = html_out.replace("Wolfwoods", "Wolfsforsts").replace("Wolfwood", "Wolfsforst")
            target.write_text(html_out, encoding="utf-8")
            built += 1
    # Pages that moved (the town was renamed, the sheets were taken off): the old addresses forward, so shared links keep working.
    for old, new in MOVED.items():
        for lang in LANGS:
            target = OUT / (PREFIX[lang] + old)
            target.parent.mkdir(parents=True, exist_ok=True)
            href = new.split("/")[-1] if old.split("/")[0] == new.split("/")[0] else "../" + new
            target.write_text(f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{esc(SITE_TITLE)}</title>'
                              f'<script>location.replace("{href}" + location.hash)</script>'
                              f'<meta http-equiv="refresh" content="0; url={href}"><link rel="canonical" href="{href}"></head>'
                              f'<body><a href="{href}">{href}</a></body></html>', encoding="utf-8")
    print(f"Built {built} pages, {len(IMAGES)} images -> {OUT}")


if __name__ == "__main__":
    main()
