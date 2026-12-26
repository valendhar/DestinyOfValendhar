"""Concept Art: every design and modeling sheet, page by page, with a "coming soon" box for each one that isn't made yet.

The sheet list comes from _builder/concept_sheets.json, which the prompt generator (gen_order.py) writes, so the pages always match the
prompt file. A sheet appears as soon as its image is saved in _builder/images/sheets/<folder>/ and the site is built.
"""
import json
import re
from pathlib import Path

from components import section
from concept_de import NAMES, SUFFIX
import nature_data
import new_sheets
from held_for_release import held
from off_site import OFF_SITE
from people_data import DE_NAME, GROUPS

SHEETS = json.loads((Path(__file__).resolve().parent.parent / "concept_sheets.json").read_text(encoding="utf-8"))
# Images filed outside the prompt list that still belong on a page (user, 2026-11-16: show every image we made).
SHEETS += [{"id": "DK-01b", "name": "Barrow architecture kit, mottled stone variant", "number": 0, "folder": "wolfwood"}]
# The bone wolf's head study and poses, made from the slice prompts (Part G) on 8 Dec 2026.
SHEETS += [{"id": "EN-06C-H", "name": "Barrow hound, head study", "number": 0, "folder": "creatures"},
           {"id": "EN-06C-P", "name": "Barrow hound, attack poses", "number": 0, "folder": "creatures"}]
# Names the story changed after gen_order.py wrote the list (8 Dec 2026: the barrow belongs to the Wolf Vigil, not a wolf-cult).
# 24 Dec 2026: the new names of the story, and no real places in the names of trees.
RENAMED = {"BL-24": "Chapel of the Sun", "DK-08": "Wolf Vigil altar and relics", "BL-07": "The inn, the Wolf's Rest", "BL-31": "Southbank Watchtower (slice end)", "AR-01": "Coat of arms of Elmara",
           "FO-01": "Beech", "FO-02": "Oak", "FO-03": "Spruce",
           # 25 Dec 2026: no working notes ("for Meshy", "for modelling") in the captions
           "BL-29-B": "Market fountain, stonework alone", "BL-29-ST": "Market fountain, statue alone",
           "BL-29-SP": "Market fountain, stag-head spout alone", "BL-29-E1": "front elevation and top plan"}
PEOPLE_RENAMED = {"Hagen": "Calder", "Hermann": "Harlan"}
NAMES["The inn, the Wolf's Rest"] = "Das Gasthaus Zur Wolfsrast"
NAMES["Chapel of the Sun"] = "Kapelle der Sonne"
for e in SHEETS:
    base, comma, rest = RENAMED.get(e["id"], e["name"]).partition(", ")
    e["name"] = PEOPLE_RENAMED.get(base, base) + comma + rest
SHEETS = [e for e in SHEETS if e["id"] not in OFF_SITE]
# The story's new people, made from the slice prompts (gen_slice_prompts.py), not from gen_order.py.
SHEETS += [{"id": f"CH-{key}-{part}", "name": f"{name}, {suffix}", "number": 0, "folder": "people"}
           for key, name in [("JOST", "Joren"), ("ELFRIEDE", "Old Elfrida"), ("CLOTILDE", "Clotilde"), ("LYVARA", "Lyvara")]
           for part, suffix in [("PT", "portrait"), ("FULL", "full body"), ("C1", "CC5 1: four-view character")]]
# The recruit squad, the barrow's new dead and rooms, and the den's scorched side: slice prompts S100-S120, filed 9 Dec 2026.
SHEETS += [{"id": f"CH-{key}-{part}", "name": f"{name}, {suffix}", "number": 0, "folder": "people"}
           for key, name in [("RUPRECHT", "Wystan"), ("AGNES", "Agnes"), ("KASPAR", "Fenn"), ("IDA", "Ida")]
           for part, suffix in [("PT", "portrait"), ("FULL", "full body")]]
SHEETS += [{"id": i, "name": n, "number": 0, "folder": f} for i, n, f in [
    ("EN-06D-S", "Vigil acolyte, design sheet", "creatures"), ("EN-06E-S", "Barrow knight, design sheet", "creatures"),
    ("EN-06F-S", "Lamp-shade, design sheet", "creatures"), ("EN-10-S", "Garrick the Huntsman, design sheet", "creatures"),
    ("EN-11-S", "The Bone Colossus, design sheet", "creatures"), ("EN-12-S", "Margery Venn, the Last Keeper, design sheet", "creatures"),
    ("DK-12", "The kennel court", "wolfwood"), ("DK-13", "The ledge path along the chasm", "wolfwood"),
    ("DK-14", "The chain landing", "wolfwood"), ("DK-15", "The keepers' cells", "wolfwood"),
    ("DK-16", "The lamp hall", "wolfwood"), ("DK-17", "The processional", "wolfwood"),
    ("FS-10", "Wolf den arena, the scorched side", "wolfwood")] if i not in {e["id"] for e in SHEETS}]
# The barrow's three mini bosses in full, and their helpers: slice prompts S127-S141, filed 22 Dec 2026.
SHEETS += [{"id": f"{key}-{part}", "name": f"{name}, {suffix}", "number": 0, "folder": "creatures"}
           for key, name in [("EN-10", "Garrick the Huntsman"), ("EN-11", "The Bone Colossus"), ("EN-12", "Margery Venn, the Last Keeper")]
           for part, suffix in [("T", "turnaround"), ("P", "move poses"), ("H", "head study"), ("W", "gear")]]
SHEETS += [{"id": i, "name": f"{n}, design sheet", "number": 0, "folder": "creatures"} for i, n in [
    ("EN-10A-S", "Garrick's bone hound"), ("EN-11A-S", "Risen thrall"), ("EN-12A-S", "Vigil keeper")]]
# Four more line-ups in the Modern Anime style, December 2026
for i, n, d in [("NP-06", "The young ones: Nivri, Saelin, Nele, Kit and Rosalie", "Die Jungen: Nivri, Saelin, Nele, Kit und Rosalie"),
                ("NP-07", "The recruit squad", "Der Rekrutentrupp"),
                ("NP-08", "Seamstress, harp maker, mage and herbalist", "Schneiderin, Harfenbauer, Magier und Kräuterkundige"),
                ("NP-09", "On the road and in the fields", "Unterwegs und auf den Feldern")]:
    SHEETS.append({"id": i, "name": n, "number": 0, "folder": "people"})
    NAMES[n] = d
BY_ID = {e["id"]: e for e in SHEETS}
EXTRA = re.compile(r"-(E1|E2|D)$")
SHOW_EN = {"CC5 1: four-view character": "model sheet"}
MISSING_DE = set()

JOBS = [("PALADIN", ("Paladin", "Paladin")), ("RANGER", ("Ranger", "Ranger")), ("WHITEMAGE", ("White Mage", "Weißmagier")),
        ("ELEMENTALIST", ("Elementalist", "Elementalist"))]


def label(ctx, e):
    """A sheet's caption in the page language."""
    return caption(ctx, e).replace(" — ", ", ")


def caption(ctx, e):
    name = e["name"]
    m = EXTRA.search(e["id"])
    if m and e["id"][:m.start()] in BY_ID:
        name = f'{BY_ID[e["id"][:m.start()]]["name"]}, {name}'
    if e["folder"] == "kit" and e["id"].startswith("KP-"):
        return name.replace("_", " ")
    for suf in sorted(SUFFIX, key=len, reverse=True):
        if name.endswith(", " + suf):
            base = name[: -len(suf) - 2]
            if ctx.lang == "de":
                if base not in NAMES:
                    MISSING_DE.add(base)
                return f"{NAMES.get(base, base)}, {SUFFIX[suf]}"
            return f"{base}, {SHOW_EN.get(suf, suf)}"
    if ctx.lang == "de":
        if name not in NAMES:
            MISSING_DE.add(name)
        return NAMES.get(name, name)
    return name


def sheet_grid(ctx, entries, tall=False, shape="", cut=False):
    """Made sheets first, then a box for each sheet still to come. cut: show an image's transparent copy <ID>-CUT where there is one
    (made by _Docs/Tools/cutout.py; the original stays as it is)."""
    made = [e for e in entries if ctx.has(e["id"])]
    todo = [e for e in entries if not ctx.has(e["id"]) and not held(e["id"])]   # a picture waiting for its release leaves no empty box
    shown = lambda i: i + "-CUT" if cut and ctx.has(i + "-CUT") else i
    figs = "".join(ctx.figure(shown(e["id"]), label(ctx, e), swap=False, note=ctx.t("Coming soon", "Demnächst")) for e in made + todo)
    return f'<div class="gallery gallery-sheets{" gallery-tall" if tall else ""}{" " + shape if shape else ""}">{figs}</div>'


def pictures(ctx, n):
    return ctx.t("1 picture" if n == 1 else f"{n} pictures", "1 Bild" if n == 1 else f"{n} Bilder")


def block(ctx, title, intro, entries, tall=False, first=False, shape="", cut=False):
    if not entries:
        return ""
    made = sum(1 for e in entries if ctx.has(e["id"]))
    count = pictures(ctx, made)
    p = f'<p class="sheet-intro">{ctx.t(*intro)}</p>' if intro else ""
    return (f'<div class="sheet-block{" first" if first else ""}" id="{slug(ctx.t(*title))}"><div class="sheet-head"><h2>{ctx.t(*title)}</h2>'
            f'<span class="sheet-count">{count}</span></div>{p}{sheet_grid(ctx, entries, tall, shape, cut)}</div>')


def slug(text):
    return "s-" + re.sub(r"[^a-z0-9]+", "-", text.lower().replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")).strip("-")


def with_index(html):
    """A row of links to each section of a long page, with how many of its sheets are made (user, 2026-11-19: easier to find
    things on the longer Concept Art pages). Only for pages with three or more sections."""
    heads = re.findall(r'<div class="sheet-block[^"]*" id="([^"]+)"><div class="sheet-head"><h2>(.*?)</h2><span class="sheet-count">(.*?)</span>', html)
    if len(heads) < 3:
        return html
    items = "".join(f'<li><a href="#{i}">{t}<span>{c.split(" ")[0]}</span></a></li>' for i, t, c in heads)
    nav = f'<nav class="sheet-index" aria-label="Sections"><ul>{items}</ul></nav>'
    k = html.find('<div class="sheet-block')
    return html[:k] + nav + html[k:] if k >= 0 else html


def pick(folder, pattern=None, exclude=None):
    out = [e for e in SHEETS if e["folder"] == folder]
    if pattern:
        out = [e for e in out if re.search(pattern, e["id"])]
    if exclude:
        out = [e for e in out if not re.search(exclude, e["id"])]
    return out


def fixed(ctx, title, intro, items, tall=False, first=False):
    """A block of images that aren't in the prompt file, such as the hero line-ups: (id, (en, de))."""
    made = sum(1 for i, _ in items if ctx.has(i))
    count = pictures(ctx, made)
    figs = "".join(ctx.figure(i, ctx.t(*c), swap=False, note=ctx.t("Coming soon", "Demnächst")) for i, c in items)
    p = f'<p class="sheet-intro">{ctx.t(*intro)}</p>' if intro else ""
    return (f'<div class="sheet-block{" first" if first else ""}" id="{slug(ctx.t(*title))}"><div class="sheet-head"><h2>{ctx.t(*title)}</h2>'
            f'<span class="sheet-count">{count}</span></div>{p}'
            f'<div class="gallery gallery-sheets{" gallery-tall" if tall else ""}">{figs}</div></div>')


# ---------------------------------------------------------------- pages
KIND = {"_TURNAROUND": ("all sides", "von allen Seiten"), "_HEAD_VIEWS": ("head", "Kopf"), "_EXPRESSIONS": ("expressions", "Gesichtsausdrücke"),
        "_POSES": ("in motion", "in Bewegung")}


def modern(ctx, title, intro, rows, kinds=tuple(KIND), first=False, note=None):
    """The Modern Anime sheets of a group: rows of (sheet id, (name en, de)). Only what exists; every sheet has the same wide shape."""
    figs = [(i + k.upper(), (f"{n[0]}, {KIND[k][0]}", f"{n[1]}, {KIND[k][1]}")) for i, n in rows for k in kinds if ctx.has(i + k)]
    return fixed(ctx, title, intro, figs, first=first) if figs else ""


def fresh(ctx, title, intro, rows):
    """New sheets, only those already drawn."""
    rows = [r for r in rows if ctx.has(r[0])]
    base = [n[0].rstrip("0123456789").rstrip() for _, n in rows]            # "Homes and yards 3" alone becomes "Homes and yards"; no gaps in the count
    rows = [(i, n if n[0] == b else tuple(x.rstrip("0123456789").rstrip() + (f" {base[:k + 1].count(b)}" if base.count(b) > 1 else "") for x in n))
            for k, ((i, n), b) in enumerate(zip(rows, base))]
    return fixed(ctx, title, intro, rows) if rows else ""


HEROES = [(f"{i}-{g}", (f"{n[0]}, {s[0]}", f"{n[1]}, {s[1]}")) for i, n in [("PALADIN", ("Paladin", "Paladin")), ("ARCHER", ("Ranger", "Ranger")),
          ("WHITEMAGE", ("White Mage", "Weißmagier")), ("ELEMENTALIST", ("Elementalist", "Elementalist"))]
          for g, s in [("F", ("female", "weiblich")), ("M", ("male", "männlich"))]]


def heroes(ctx):
    full = [(f"FULL_{j}_{g}", (f"{n[0]}, {s[0]}", f"{n[1]}, {s[1]}")) for j, n in JOBS for g, s in [("F", ("female", "weiblich")), ("M", ("male", "männlich"))]]
    return section(
        fixed(ctx, ("Line-ups", "Aufstellungen"), ("The four jobs side by side, to compare height and shape.", "Die vier Jobs nebeneinander, um Größe und Umriss zu vergleichen."),
              [("PC-GROUP-M", ("The four jobs, men", "Die vier Jobs, Männer")), ("PC-GROUP-F", ("The four jobs, women", "Die vier Jobs, Frauen"))], first=True)
        + fixed(ctx, ("Full body", "Ganzer Körper"), ("The source of truth for each hero's face, build and outfit.",
                                                     "Die verbindliche Vorlage für Gesicht, Statur und Ausrüstung jedes Helden."), full, tall=True)
        + modern(ctx, ("Character sheets", "Charakterblätter"), ("All sides, the head, and nine moods for each hero.", "Alle Seiten, der Kopf und neun Stimmungen für jeden Helden."), HEROES)
        + block(ctx, ("Model sheets", "Modellblätter"), ("Four straight views of each hero, used to build the character in Character Creator 5.",
                                                        "Vier gerade Ansichten jedes Helden, als Vorlage für den Bau der Figur in Character Creator 5."),
                pick("heroes", r"-C1$")))


CAST = [("ROLAND", "Captain Roland", "Hauptmann Roland"), ("JOST", "Joren", "Joren"), ("LIORA", "Liora", "Liora"), ("OSRIC", "Osric", "Osric"), ("BRON", "Bron", "Bron"), ("HAGEN", "Calder", "Calder"),
        ("MIRA", "Mira", "Mira"), ("ELWYN", "Elwyn", "Elwyn"), ("HERMANN", "Harlan", "Harlan"), ("ELFRIEDE", "Old Elfrida", "Die alte Elfrida"),
        ("CLOTILDE", "Clotilde", "Clotilde"), ("LYVARA", "Lyvara", "Lyvara")]


def people(ctx):
    out = modern(ctx, ("The main cast", "Die Hauptfiguren"), ("The people who send you out of Elmara, and take you back in.", "Die Leute, die dich aus Elmara hinausschicken und wieder aufnehmen."),
                 [(i, (e, d)) for i, e, d in CAST], ("_TURNAROUND", "_EXPRESSIONS"), first=True)
    for (key, title), intro, folk in GROUPS:
        out += modern(ctx, title, intro, [(i, (n, DE_NAME.get(n, n))) for i, n, _ in folk], ("_TURNAROUND", "_EXPRESSIONS"))
    out += modern(ctx, ("From the border villages", "Aus den Grenzdörfern"), ("They came with one cart and whatever fitted on it.", "Sie kamen mit einem Karren und dem, was darauf passte."),
                  [("HANNA", ("Hanna", "Hanna")), ("WICK", ("Old Wick", "Der alte Wick")), ("FARROW", ("Goodman Farrow", "Gevatter Farrow")), ("POSY", ("Posy", "Posy")), ("PELL", ("Pell", "Pell"))], ("_TURNAROUND",))
    out += modern(ctx, ("Town guards", "Stadtwachen"), None, [("GUARD-M", ("Guard", "Wächter")), ("GUARD-F", ("Guard", "Wächterin"))], ("_TURNAROUND",))
    return section(out + block(ctx, ("Townsfolk", "Stadtbewohner"), ("Line-ups for the people who fill the streets, the market and the inn.",
                                                                    "Gruppenbilder für die Leute auf den Gassen, auf dem Markt und im Gasthaus."), pick("people", r"^NP-"))
                   + fresh(ctx, ("From farther away", "Von weiter her"), None, [
                       ("NP-11", ("The people from the border villages", "Die Leute aus den Grenzdörfern")),
                       ("NP-12", ("The five peoples of Valendhar", "Die fünf Völker Valendhars"))]))


BEASTS = [
    (("Wolves and the Alpha", "Wölfe und der Alpha"), ("From the road pack to the wolf that leads it.", "Vom Rudel an der Straße bis zum Wolf, der es anführt."),
     [("GREY-WOLF", ("Grey wolf", "Grauer Wolf")), ("DARK-WOLF", ("Dark wolf", "Dunkler Wolf")), ("ALPHA", ("The Alpha", "Der Alpha"))]),
    (("Beasts of the forest", "Tiere des Waldes"), None, [("BOAR", ("Wild boar", "Wildschwein")), ("BEAR", ("Brown bear", "Braunbär"))]),
    (("Road bandits", "Straßenräuber"), None, [("BANDIT-FOOTPAD", ("Footpad", "Wegelagerer")), ("BANDIT-ARCHER", ("Bandit archer", "Räuberschütze")),
                                               ("BANDIT-LEADER", ("Bandit leader", "Räuberhauptmann"))]),
    (("The night on the wall", "Die Nacht auf der Mauer"), ("Captain Rusk is paid by the lamp.", "Hauptmann Rusk wird pro Lampe bezahlt."),
     [("RUSK", ("Captain Rusk", "Hauptmann Rusk"))]),
    (("Beneath the hill", "Unter dem Hügel"), ("The barrow's dead, the keepers who stayed, and a Warden who is not who he looks like.",
                                              "Die Toten im Hügelgrab, die Hüter, die geblieben sind, und ein Wächter, der nicht der ist, nach dem er aussieht."),
     [("ULFAR", ("Ulfar in life", "Ulfar zu Lebzeiten")), ("SKELETON-WARRIOR", ("Skeleton warrior", "Skelettkrieger")), ("SKELETON-ARCHER", ("Skeleton archer", "Skelettschütze")), ("BARROW-HOUND", ("Barrow hound", "Grabhund")),
      ("ACOLYTE", ("Vigil acolyte", "Akolyth der Wache")), ("BARROW-KNIGHT", ("Barrow knight", "Grabritter")), ("LAMP-SHADE", ("Lamp-shade", "Lampenschatten")),
      ("BARROW-WARDEN", ("The Barrow Warden", "Der Hügelgrabwächter")), ("WARDEN-SPIRIT", ("The Warden's second breath", "Der zweite Atem des Wächters"))]),
    (("The mini bosses of the barrow", "Die Zwischenbosse des Hügelgrabs"), ("Each one stands beside its helper.", "Jeder steht neben seinem Helfer."),
     [("GERWIN", ("Garrick the Huntsman", "Garrick der Jäger")), ("GERWINS-HOUND", ("Garrick's bone hound", "Garricks Knochenhund")), ("BONE-COLOSSUS", ("The Bone Colossus", "Der Knochenkoloss")),
      ("THRALL", ("Risen thrall", "Auferstandener Knecht")), ("MARGARETHE", ("Margery Venn", "Margery Venn")), ("VIGIL-KEEPER", ("Vigil keeper", "Hüter der Wache"))]),
    (("Dog and cat", "Hund und Katze"), ("Tousle and Minka, who run the town.", "Tousle und Minka, denen die Stadt gehört."), [("DOG", ("Tousle", "Tousle")), ("CAT", ("Minka", "Minka"))]),
]


def creatures(ctx):
    return section("".join(modern(ctx, t, i, rows, first=not k) for k, (t, i, rows) in enumerate(BEASTS))
                   + block(ctx, ("Animals of the wood", "Tiere im Wald"), None, pick("creatures", r"^CR-(0[4-7]|09|10)"))
                   + block(ctx, ("Farm animals", "Hoftiere"), None, pick("creatures", r"^AN-(?!06)"))
                   + fresh(ctx, ("More animals", "Weitere Tiere"), ("Everything that hops, swims and flies around Elmara.", "Alles, was rund um Elmara hüpft, schwimmt und fliegt."), new_sheets.rows(new_sheets.ANIMALS))
                   + fresh(ctx, ("Spirits and small wonders", "Geister und kleine Wunder"), None, [(i, n) for i, n, _ in nature_data.SPIRITS]))


def buildings(ctx):
    return section(
        block(ctx, ("Landmarks and houses", "Wahrzeichen und Häuser"), ("Each building of Elmara, with straight elevations and construction details "
                                                                         "for the larger ones.", "Jedes Gebäude von Elmara, für die größeren mit geraden "
                                                                         "Ansichten und Baudetails."), pick("buildings", r"^BL-"), first=True)
        + block(ctx, ("Bridges and signposts", "Brücken und Wegweiser"), None, pick("buildings", r"^ST-"))
        + fresh(ctx, ("New houses", "Neue Häuser"), ("Homes and workshops for everyone who moved in lately, and one ruin that was here long before.", "Häuser und Werkstätten für alle, die zuletzt eingezogen sind, und eine Ruine, die schon lange vorher da war."), new_sheets.houses())
        + fresh(ctx, ("Wood, stone and cloth", "Holz, Stein und Stoff"), ("Bridges, stairs, arbours and platforms that make a street worth climbing.", "Brücken, Treppen, Lauben und Plattformen, für die sich das Klettern lohnt."), new_sheets.rows(new_sheets.BUILT)))


def props(ctx):
    return section(
        block(ctx, ("Street and yard", "Gasse und Hof"), None, pick("props", r"^EX-"), first=True)
        + fresh(ctx, ("Amber and lamps", "Bernstein und Lampen"), ("What the whole story hangs on, in the plainest iron there is.", "Woran die ganze Geschichte hängt, im schlichtesten Eisen, das es gibt."), [
            ("OBJ-O01", ("The amber from the brook", "Der Bernstein aus dem Bach")), ("OBJ-O02", ("Ward lamps: burning, dying, spent", "Schutzlampen: brennend, erlöschend, verbraucht")),
            ("OBJ-O03", ("The lamp cart", "Der Lampenkarren")), ("OBJ-O04A", ("Artifacts for everyday work", "Artefakte für den Alltag")),
            ("OBJ-O06", ("What was found: token, scale, spoke, leaf", "Was gefunden wurde: Marke, Schuppe, Speiche, Blatt")),
            ("OBJ-O07", ("The camp of the border villages", "Das Lager der Grenzdörfer"))])
        + fresh(ctx, ("Signs", "Zeichen"), None, [
            ("SIGN-Z01", ("Church of the Sun", "Kirche der Sonne")), ("SIGN-Z02", ("Temple of Arcadhos", "Tempel des Arcadhos")),
            ("SIGN-Z03", ("The marks of the four guilds", "Die Zeichen der vier Gilden")), ("SIGN-ILLYRON", ("Illyron", "Illyron")),
            ("SIGN-FIVE", ("Order of the Five", "Orden der Fünf")), ("SIGN-AMBER", ("The amber guilds", "Die Bernsteingilden")),
            ("SIGN-CORTONA", ("Cortona", "Cortona")), ("SIGN-ELLYRVALD", ("Ellyrvald, the land of the Shumadii", "Ellyrvald, das Land der Shumadii")),
            ("SIGN-VIGIL", ("The Wolf Vigil", "Die Wolfswacht")), ("SIGN-HOST", ("The Black Dragon Host", "Das Heer des Schwarzen Drachen"))])
        + block(ctx, ("The market", "Der Markt"), None, pick("props", r"^MK-"))
        + block(ctx, ("Workshops", "Werkstätten"), None, pick("props", r"^WS-"))
        + block(ctx, ("Lights", "Licht"), None, pick("props", r"^LT-"))
        + block(ctx, ("Trees, gardens and fields", "Bäume, Gärten und Felder"), ("The town linden, the orchards, the kitchen gardens and the fields outside the wall.",
                                                                              "Die große Linde, die Obstbäume, die Küchengärten und die Felder vor der Mauer."),
                pick("props", r"^(FO|PL)-"))
        + block(ctx, ("Furniture and interiors", "Möbel und Innenräume"), None, pick("props", r"^IN-"))
        + block(ctx, ("Items", "Gegenstände"), ("Loot, crafting materials, potions and food.", "Beute, Handwerksmaterial, Tränke und Speisen."),
                pick("props", r"^IM-"))
        + block(ctx, ("Coats of arms", "Wappen"), ("The town's oak and the kingdom's crowned eagle, the two symbols on banners, signs and shields.",
                                                   "Die Eiche der Stadt und der gekrönte Adler des Königreichs, die beiden Zeichen auf Bannern, Schildern und Schilden."),
                pick("props", r"^AR-"))
        + fresh(ctx, ("Shop goods", "Waren in den Läden"), ("What stands on the shelves, and what is hidden behind them.", "Was in den Regalen steht, und was dahinter versteckt ist."), new_sheets.rows(new_sheets.SHOPS))
        + fresh(ctx, ("Room by room", "Raum für Raum"), None, new_sheets.rows(new_sheets.PLACES))
        + fresh(ctx, ("Streets and festivals", "Gassen und Feste"), None, new_sheets.rows(new_sheets.STREET))
        + fresh(ctx, ("Things to find", "Dinge zum Entdecken"), None, new_sheets.rows(new_sheets.FINDS)))


def wolfwood(ctx):
    return section(
        block(ctx, ("Places in the forest", "Orte im Wald"), None, pick("wolfwood", r"^FS-"), first=True)
        + block(ctx, ("Trees", "Bäume"), None, pick("wolfwood", r"^FO-"))
        + block(ctx, ("Plants", "Pflanzen"), None, pick("wolfwood", r"^PL-"))
        + block(ctx, ("Rocks and deadwood", "Felsen und Totholz"), None, pick("wolfwood", r"^RK-"))
        + block(ctx, ("The barrow", "Das Hügelgrab"), ("The dungeon beneath the hill: its halls, its bridge and the boss chamber.",
                                                       "Der Dungeon unter dem Hügel: seine Hallen, seine Brücke und die Kammer des Endgegners."), pick("wolfwood", r"^DK-"))
        + fresh(ctx, ("New trees and plants", "Neue Bäume und Pflanzen"), None, new_sheets.rows(new_sheets.PLANTS)))


def kit(ctx):
    return section(
        block(ctx, ("Materials", "Materialien"), ("Seamless surfaces for plaster, timber, stone and roofs. Each one tiles across a whole wall.",
                                                  "Nahtlose Oberflächen für Putz, Holz, Stein und Dächer. Jede wiederholt sich über eine ganze Wand."),
              pick("kit", r"^KM-"), first=True, shape="gallery-square")
        + block(ctx, ("Trim sheets", "Trim Sheets"), ("Carved and edged strips that dress beams, stone and roof edges.",
                                                      "Geschnitzte und gekantete Streifen für Balken, Stein und Dachkanten."), pick("kit", r"^KX-"))
        + block(ctx, ("How the kit fits together", "Wie das Baukastensystem zusammenpasst"), ("Every house is built from the same reusable pieces: "
                                                                                              "sills, posts, braces, panels, windows and roofs.",
                                                                                              "Jedes Haus entsteht aus denselben wiederverwendbaren Teilen: "
                                                                                              "Schwellen, Pfosten, Streben, Gefache, Fenster und Dächer."),
                pick("kit", r"^KE-"))
        + block(ctx, ("Kit pieces", "Bauteile"), ("The detailed single pieces: doors, carved brackets, chimney caps and more.",
                                                  "Die detaillierten Einzelteile: Türen, geschnitzte Knaggen, Schornsteinköpfe und mehr."), pick("kit", r"^KP-")))


HIST = json.loads((Path(__file__).resolve().parent.parent / "historical.json").read_text(encoding="utf-8"))


HIST_SHOWN = 4     # the page shows at most 4 examples per type; the registry (and the asset library) holds them all (user, 2026-11-15)


def hist_shown(ctx, pieces):
    """The examples a type shows: pieces marked "site": true first, then registry order; only pieces with an image, unless none has one."""
    have = [p for p in pieces if ctx.has(p["id"].upper())]
    pool = have or pieces
    return (sorted(pool, key=lambda p: not p.get("site")))[:HIST_SHOWN]


def historical(ctx):
    """One block per category and type: up to HIST_SHOWN reference images (user, 2026-11-11: no mesh renders on the page)."""
    out, first = [], True
    for cat, c in HIST["categories"].items():
        for typ, t in c["types"].items():
            pieces = [p for p in HIST["pieces"] if p["category"] == cat and p["type"] == typ]
            shown = hist_shown(ctx, pieces)
            figs = ""
            for p in shown:
                name = ctx.t(*p["name"])
                figs += ctx.figure(p["id"].upper(), name, swap=False, note=ctx.t("Coming soon", "Demnächst"))
            title = f'{ctx.t(c.get("en", cat), c["de"])}: {ctx.t(t.get("en", typ), t["de"])}'  # display names; the keys are folder names
            count = ctx.t(f"{len(shown)} of {len(pieces)} shown", f"{len(shown)} von {len(pieces)} gezeigt")
            out.append(f'<div class="sheet-block{" first" if first else ""}" id="{slug(title)}"><div class="sheet-head"><h2>{title}</h2>'
                       f'<span class="sheet-count">{count}</span></div><p class="sheet-intro">{ctx.t(*t["intro"])}</p>'
                       f'<div class="gallery gallery-sheets{" gallery-tall" if t.get("tall") else ""}">{figs}</div></div>')  # tall pieces in 3:4 cards
            first = False
    return section(f'<p class="sheet-intro" style="margin-bottom:48px">{ctx.t(HIST_INTRO[0], HIST_INTRO[1])}</p>' + "".join(out))


HIST_INTRO = ("Real historical details, from brackets and balusters to newel posts. Each one is the reference for a 3D piece of the "
              "town's detailing.",
              "Echte historische Details, von Konsolen und Balustern bis zu Treppenpfosten. Jedes ist die Vorlage für ein 3D-Teil, das "
              "die Stadt im Detail ausgestaltet.")


def gear(ctx):
    return section(
        block(ctx, ("Cosmetic sets", "Kosmetische Sets"), ("Outfits a player can wear over their gear, shown without a body.",
                                                          "Kleidung, die man über der Ausrüstung tragen kann, ohne Körper gezeigt."), pick("gear"), first=True))


SUB = [
    ("concept/heroes.html", ("Heroes", "Helden"), "FULL_PALADIN_F", heroes, "heroes"),
    ("concept/people.html", ("People of Elmara", "Die Leute von Elmara"), "LENI_TURNAROUND", people, "people"),
    ("concept/creatures.html", ("Creatures & Enemies", "Kreaturen & Gegner"), "ALPHA_TURNAROUND", creatures, "creatures"),
    ("concept/buildings.html", ("Buildings & Landmarks", "Gebäude & Wahrzeichen"), "BL-06", buildings, "buildings"),
    ("concept/props.html", ("Props & Interiors", "Requisiten & Innenräume"), None, props, "props"),
    ("concept/wolfwood.html", ("Wolfwood & Barrow", "Wolfwood & Hügelgrab"), "DK-02", wolfwood, "wolfwood"),
    ("concept/gear.html", ("Gear & Costumes", "Ausrüstung & Kostüme"), None, gear, "gear"),
]
LEDE = {
    "heroes": ("The four jobs, each as a man and a woman.", "Die vier Jobs, jeweils als Mann und als Frau."),
    "people": ("The townsfolk of Elmara.", "Die Leute von Elmara."),
    "creatures": ("Everything that hunts in the Wolfwood, waits on the road or sleeps beneath the hill.",
                  "Alles, was im Wolfwood jagt, an der Straße lauert oder unter dem Hügel schläft."),
    "buildings": ("The town, building by building.", "Die Stadt, Haus für Haus."),
    "props": ("What fills the streets, the workshops and the rooms.", "Was die Gassen, Werkstätten und Zimmer füllt."),
    "wolfwood": ("The forest, its stones and the barrow beneath the hill.", "Der Wald, seine Steine und das Hügelgrab unter dem Hügel."),
    "kit": ("The reusable pieces every building in Elmara is made from.", "Die wiederverwendbaren Teile, aus denen jedes Gebäude in Elmara besteht."),
    "historical": ("Historical details, rebuilt piece by piece.", "Historische Details, Stück für Stück nachgebaut."),
    "gear": ("Outfits for the cosmetic wardrobe.", "Kleidung für die kosmetische Garderobe."),
}


def overview(ctx):
    t = ctx.t
    cards = []
    for path, title, cover, fn, folder in SUB:
        made = len(set(re.findall(r'assets/img/full/([^"]+)\.webp', fn(ctx))))
        firsts = [e["id"] for e in SHEETS if e["folder"] == folder and ctx.has(e["id"])]
        img = cover if cover and ctx.has(cover) else (firsts[0] if firsts else (cover or "CONCEPT-" + folder.upper()))
        fig = ctx.figure(img, alt=ctx.t(*title), swap=False, link=False, note=t("Coming soon", "Demnächst"))
        cards.append(f'<a class="concept-card" href="{ctx.url(path)}">{fig}<span class="concept-card-text"><span class="concept-card-title">{ctx.t(*title)}</span>'
                     f'<span class="concept-card-lede">{ctx.t(*LEDE[folder])}</span>'
                     f'<span class="sheet-count">{t(f"{made} pictures", f"{made} Bilder")}</span></span></a>')
    return section(f"""
<div class="intro" style="margin-bottom:56px">
  <div class="prose">
    <p class="big">{t("The working drawings behind the game: every hero, townsperson, creature, building and prop, drawn before it is built.",
                      "Die Arbeitszeichnungen hinter dem Spiel: jeder Held, jeder Stadtbewohner, jede Kreatur, jedes Gebäude und jedes "
                      "Requisit, gezeichnet, bevor es gebaut wird.")}</p>
    <p>{t("Everything is drawn in one modern anime style, with clean lines and flat, clear colours. Many sheets show an object from several sides, "
          "because they guide the 3D models.",
          "Alles ist in einem modernen Anime-Stil gezeichnet, mit klaren Linien und flachen, sauberen Farben. Viele Blätter zeigen ein Objekt von "
          "mehreren Seiten, weil sie als Vorlage für die 3D-Modelle dienen.")}</p>
  </div>
</div>
<div class="concept-cards">{"".join(cards)}</div>""")


PAGES = {
    "concept/index.html": dict(
        title=("Concept Art", "Konzeptkunst"), kicker=("Concept Art", "Konzeptkunst"),
        lede=("Design and modeling sheets for everything in the vertical slice.", "Design- und Modellblätter für alles in der Vertical Slice."),
        banner=["BE-01", "KA-01"], body=overview),
}
for _path, _title, _cover, _fn, _folder in SUB:
    PAGES[_path] = dict(title=_title, kicker=("Concept Art", "Konzeptkunst"), lede=LEDE[_folder], banner=None,
                        body=lambda ctx, fn=_fn: with_index(fn(ctx)))
