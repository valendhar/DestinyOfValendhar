"""Shared building blocks for page modules."""


def T(ctx, v):
    """Resolve an (en, de) pair for the current page language; plain strings pass through."""
    return ctx.t(*v) if isinstance(v, (tuple, list)) else v


def paras(ctx, items):
    return "".join(f"<p>{T(ctx, p)}</p>" for p in items)


def feature(ctx, img, kicker, title, text, flip=False, caption=None, extra=""):
    """Image beside a text block; flip puts the image on the right. text: list of (en, de) paragraphs or html."""
    cls = " flip" if flip else ""
    k = f'<p class="kicker">{T(ctx, kicker)}</p>' if kicker else ""
    body = paras(ctx, text) if isinstance(text, list) else text
    title = T(ctx, title)
    return (f'<div class="feature{cls}"><div class="feature-media">{ctx.figure(img, T(ctx, caption) if caption else None, alt=title)}</div>'
            f'<div class="feature-text">{k}<h3>{title}</h3>{body}{extra}</div></div>')


def facts(ctx, rows):
    return '<dl class="facts">' + "".join(f"<div><dt>{T(ctx, k)}</dt><dd>{T(ctx, v)}</dd></div>" for k, v in rows) + "</dl>"


def tags(ctx, pairs):
    if not pairs:
        return ""
    return '<p class="tags">' + "".join(f"<span>{T(ctx, p)}</span>" for p in pairs) + "</p>"


def quote(ctx, line, who):
    """A spoken line, drawn as the game's dialogue window: the speaker on a name plate, the line, the amber "next" marker.
    site.js writes the line out once when it comes into view; without JavaScript it simply stands there."""
    return (f'<figure class="dialog"><figcaption class="dialog-name">{T(ctx, who)}</figcaption>'
            f'<blockquote class="dialog-line"><p>{T(ctx, line)}</p></blockquote>'
            '<span class="dialog-next" aria-hidden="true"></span></figure>')


def party(ctx, label, slots, cls=""):
    """The game's party menu: a row of faces in a silver-framed window, an amber cursor on the one pointed at,
    and below it that one's status card. slots: dicts with href, img, name, colour and rows [(label, value)].
    Each face still links to its section; without JavaScript the row works as plain links and the card stays hidden."""
    cells = []
    for k, sl in enumerate(slots):
        info = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in sl["rows"])
        cells.append(f'<li style="--tint:{sl["colour"]}"><a href="{sl["href"]}"{' aria-current="true"' if k == 0 else ""}>'
                     f'{ctx.figure(sl["img"], alt="", link=False)}<b>{sl["name"]}</b></a>'
                     f'<div class="party-info" hidden><p class="party-card-name">{sl["name"]}</p><dl>{info}</dl></div></li>')
    return (f'<nav class="party {cls}" aria-label="{label}"><ul class="party-row">{"".join(cells)}</ul>'
            '<span class="party-cursor" aria-hidden="true"></span><div class="party-card" aria-hidden="true"></div></nav>')


def loops(ctx, rows, cls=""):
    """Numbered steps: rows of (label, text)."""
    items = "".join(f'<li><span class="loop-label">{T(ctx, a)}</span><p>{T(ctx, b)}</p></li>' for a, b in rows)
    return f'<ol class="loops {cls}">{items}</ol>'


def modes(ctx, rows):
    """Small cards: rows of (kicker, title, text), or (kicker, title, text, image id) for a card with a picture on top,
    shown only once that picture is made."""
    def card(k, h, p, img=None):
        fig = ctx.figure(img, caption=T(ctx, h), alt=T(ctx, h), cls="mode-fig", show_caption=False) if img and ctx.has(img) else ""
        return f'<div class="mode">{fig}<p class="kicker">{T(ctx, k)}</p><h3>{T(ctx, h)}</h3><p>{T(ctx, p)}</p></div>'
    items = "".join(card(*r) for r in rows)
    return f'<div class="modes">{items}</div>'


def table(ctx, head, rows, cls=""):
    """head: list of (en, de); rows: lists whose first cell becomes a row header."""
    th = "".join(f"<th scope=\"col\">{T(ctx, h)}</th>" for h in head)
    body = ""
    for r in rows:
        first, rest = r[0], r[1:]
        body += f'<tr><th scope="row">{T(ctx, first)}</th>' + "".join(f"<td>{T(ctx, c)}</td>" for c in rest) + "</tr>"
    return f'<div class="table-wrap"><table class="data-table {cls}"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def catalog(ctx, rows, cls=""):
    """Pictures with an ID, a name and one line. rows: (image_id, name, line)."""
    items = []
    for img, name, line in rows:
        nm = T(ctx, name)
        ln = f"<p>{T(ctx, line)}</p>" if line else ""
        items.append(f'<article class="cat-item">{ctx.figure(img, alt=nm)}'
                     f'<p class="cat-id">{img}</p><h3>{nm}</h3>{ln}</article>')
    return f'<div class="catalog {cls}">{"".join(items)}</div>'


def back(ctx, path, label):
    return f'<p class="back"><a class="text-link" href="{ctx.url(path)}">{T(ctx, label)}</a></p>'


def section(inner, cls=""):
    return f'<section class="wrap section {cls}">{inner}</section>'


def compare(ctx, old, new, title):
    """Two pictures of the same place, one on top of the other; a slider moves the seam."""
    if not (ctx.has(old) and ctx.has(new)):
        return ""
    t = ctx.t
    return f"""<figure class="compare">
  <div class="compare-frame"><img src="{ctx.img_src(new, "full", swap=False)}" alt="{T(ctx, title)}, {t("new look", "neuer Stil")}" loading="lazy" decoding="async">
  <img src="{ctx.img_src(old, "full", swap=False)}" alt="{T(ctx, title)}, {t("first look", "erster Stil")}" loading="lazy" decoding="async"></div>
  <div class="compare-labels"><span>{t("New look", "Neuer Stil")}</span><span>{t("First look", "Erster Stil")}</span></div>
  <input type="range" min="0" max="100" value="55" aria-label="{t("Show more of the new or the first look", "Mehr vom neuen oder vom ersten Stil zeigen")}: {T(ctx, title)}">
</figure>"""


def daytime(ctx, views, alt):
    """One place in different light: views of (picture id, (button en, de)). Needs at least two pictures."""
    views = [v for v in views if ctx.has(v[0])]
    if len(views) < 2:
        return ""
    pics = "".join(f'<img src="{ctx.img_src(i, "full", swap=False)}" alt="{T(ctx, alt)}, {T(ctx, n)}" loading="lazy" decoding="async"{" class=on" if not k else ""}>'
                   for k, (i, n) in enumerate(views))
    tabs = "".join(f'<button type="button" aria-pressed="{"false" if k else "true"}">{T(ctx, n)}</button>' for k, (i, n) in enumerate(views))
    return f'<div class="daytime"><div class="daytime-frame">{pics}</div><div class="daytime-tabs">{tabs}</div></div>'
