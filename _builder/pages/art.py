"""Art: key art, scenes of the buildings, the Wolfwood and the barrow, views and interiors."""
from components import compare, section


def key_art(ctx):
    t = ctx.t
    swatches = [
        ("#62B5EE", t("Clear sky", "Klarer Himmel")), ("#FFF6E4", t("Lime plaster", "Kalkputz")),
        ("#D8584A", t("Clay tile", "Tonziegel")), ("#A9D84E", t("Sunlit leaves", "Laub in der Sonne")),
        ("#6B6FB8", t("Shade", "Schatten")), ("#FFC45C", t("Lantern light", "Laternenlicht")),
    ]
    sw = "".join(f'<li><span class="swatch" style="background:{c}"></span><span class="sw-name">{n}</span>'
                 f'<span class="sw-hex">{c}</span></li>' for c, n in swatches)
    return section(f"""
<div class="intro" style="margin-bottom:64px">
  <div class="prose">
    <p class="big">{t("Modern anime, painted by hand: clean lines and lively faces for the people, soft light and open skies for the world "
                      "they walk through.",
                      "Moderner Anime, von Hand gemalt: klare Linien und lebendige Gesichter für die Figuren, weiches Licht und weite "
                      "Himmel für die Welt, durch die sie gehen.")}</p>
    <p>{t("The default light is a clear day after rain: a warm sun, blue-violet shade that never turns black, and tall cream-white clouds. "
          "Below the hill the page turns to night, and every lamp counts.",
          "Das Standardlicht ist ein klarer Tag nach dem Regen: eine warme Sonne, blauviolette Schatten, die nie schwarz werden, und hohe, "
          "cremeweiße Wolken. Unter dem Hügel wird es Nacht, und jede Lampe zählt.")}</p>
  </div>
  <div><ul class="swatches swatches-3">{sw}</ul></div>
</div>
{ctx.gallery([
    ("KA-01", t("The main street at noon", "Die Hauptgasse am Mittag")),
    ("KA-02", t("Market day around the fountain", "Markttag am Brunnen")),
    ("KA-03", t("Arrival at the Rune Portal", "Ankunft am Runenportal")),
    ("KA-04", t("The forge", "Die Schmiede")),
    ("KA-05", t("Wolves at the forest edge", "Wölfe am Waldrand")),
    ("KA-06", t("Inside the Wolfwood", "Im Wolfwood")),
    ("KA-07", t("The wolf den", "Der Wolfsbau")),
    ("KA-08", t("Elmara at night", "Elmara bei Nacht")),
    ("VL-02", t("The alarm bell at dusk", "Die Alarmglocke in der Dämmerung")),
    ("KA-09", t("Misty dawn at the mill pond", "Nebliger Morgen am Mühlteich")),
], "gallery-2")}
<h2 id="looks" style="margin-top:96px">{t("How the look changed", "Wie sich der Stil verändert hat")}</h2>
<p class="lede">{t("Valendhar began as a painted, half-realistic world. Pull the slider to see the same places in their first look and in the new one.",
                   "Valendhar begann als gemalte, halbrealistische Welt. Zieh am Regler und sieh dieselben Orte im ersten und im neuen Stil.")}</p>
<div class="compares">{compare(ctx, "OLD-ACT-BE-01", "ACT-BE-01", ("Elmara from the air", "Elmara aus der Luft"))}
{compare(ctx, "OLD-ACT-KA-01", "ACT-KA-01", ("The main street", "Die Hauptgasse"))}</div>""")


def scenes(ctx, *groups):
    """Galleries of scenes, each with its own heading. A picture that is not there yet is left out."""
    out = ""
    for title, rows in groups:
        rows = [(i, ctx.t(*c)) for i, c in rows if ctx.has(i)]
        if rows:
            top = ' style="margin-top:72px"' if out else ""
            out += f'<h2{top}>{ctx.t(*title)}</h2>' + ctx.gallery(rows, "gallery-2 gallery-169")
    return section(out)


def landmarks(ctx):
    return scenes(ctx,
        (("Walls, gates and towers", "Mauern, Tore und Türme"), [
            ("LAND-NORTHGATE", ("The North Gate closes at dusk, with or without the last wagon", "Das Nordtor schließt in der Dämmerung, mit dem letzten Wagen oder ohne ihn")),
            ("LAND-WATCHTOWER", ("The watchtower, and the last lamp still burning on the wall", "Der Wachturm und die letzte Lampe, die auf der Mauer noch brennt")),
            ("LAND-MAGETOWER", ("A lesson in Elwyn's tower gets out of hand", "In Elwyns Turm gerät eine Übung außer Kontrolle")),
            ("LAND-PORTAL", ("The Rune Portal wakes", "Das Runenportal erwacht")),
            ("HAYN-BANNER", ("Harvest time at the town gate", "Erntezeit am Stadttor")),
            ("VL-02", ("The alarm bell at dusk", "Die Alarmglocke in der Dämmerung")),
        ]),
        (("Halls, houses and roofs", "Hallen, Häuser und Dächer"), [
            ("LAND-TOWNHALL", ("Over the roofs to the town hall", "Über die Dächer zum Rathaus")),
            ("LAND-INN", ("The Wolf's Rest has a door that opens at any hour", "In der Wolfsrast geht die Tür zu jeder Stunde auf")),
            ("LAND-CHAPEL", ("The Chapel of the Sun in the storm", "Die Kapelle der Sonne im Gewitter")),
            ("LAND-MILL", ("The watermill after a night of rain", "Die Wassermühle nach einer Regennacht")),
            ("LIFE-WALL", ("The town wall is never quite finished", "Die Stadtmauer wird nie ganz fertig")),
            ("KA-04", ("The forge", "Die Schmiede")),
        ]),
        (("On the road", "Auf der Straße"), [
            ("LAND-BRIDGE", ("One bridge, one shield, too many bandits", "Eine Brücke, ein Schild, zu viele Banditen")),
            ("ACT-WARTE-ARRIVAL", ("The Southbank Watchtower, with Illyron below", "Der Wachturm am Südufer, darunter Illyron")),
        ]))


def wolfwood(ctx):
    return scenes(ctx,
        (("In the forest", "Im Wald"), [
            ("WOOD-STONES", ("The thorn boar does not care about old stones", "Der Dornenkeiler hält nichts von alten Steinen")),
            ("WOOD-RUIN", ("The ruined watchtower, one step short", "Der verfallene Wachturm, dem eine Stufe fehlt")),
            ("WOOD-FALLS", ("The stream crossing, frozen in one blow", "Die Furt am Bach, mit einem Schlag gefroren")),
            ("WOOD-STAND", ("The hunting stand comes down", "Der Hochsitz fällt")),
            ("WOOD-CUTTERS", ("Night at the woodcutters' camp", "Nacht im Lager der Holzfäller")),
            ("KA-07", ("The wolf den", "Der Wolfsbau")),
            ("KA-06", ("Inside the Wolfwood", "Im Wolfwood")),
            ("KA-05", ("Wolves at the forest edge", "Wölfe am Waldrand")),
        ]),
        (("Under the hill", "Unter dem Hügel"), [
            ("TOMB-DOOR", ("Somebody opened the barrow", "Jemand hat das Hügelgrab geöffnet")),
            ("TOMB-KENNEL", ("The kennel court, when the bars go up", "Der Zwingerhof, wenn die Gitter hochgehen")),
            ("TOMB-LEDGE", ("The ledge path, and what is left of it", "Der Pfad am Abgrund und was davon übrig ist")),
            ("TOMB-CHAINS", ("Four chains hold the landing. Now three", "Vier Ketten halten die Plattform. Jetzt noch drei")),
            ("TOMB-LAMPS", ("The lamp hall burns again", "Die Lampenhalle brennt wieder")),
            ("TOMB-WOLVES", ("The processional falls behind you", "Hinter dir stürzt der Prozessionsgang ein")),
            ("DG-03", ("The bridge over the chasm", "Die Brücke über dem Abgrund")),
            ("DG-04", ("The Barrow Warden wakes", "Der Hügelgrabwächter erwacht")),
        ]),
        (("The halls before you came", "Die Hallen, bevor du kamst"), [
            ("DK-02", ("The entrance hall", "Die Eingangshalle")),
            ("DK-15", ("The keepers' cells", "Die Zellen der Wächter")),
            ("DK-16", ("The lamp hall", "Die Lampenhalle")),
            ("DK-04", ("The boss chamber", "Die Kammer des Endgegners")),
        ]))


def views(ctx):
    t = ctx.t
    return section(f"""
<h2>{t("From above", "Von oben")}</h2>
{ctx.gallery([
    ("BE-01", t("Aerial from the south-east", "Luftbild von Südosten")),
    ("BE-02", t("From the north-west, over the forest", "Von Nordwesten, über den Wald")),
], "gallery-2")}
<h2 style="margin-top:72px">{t("Around the town", "Rund um die Stadt")}</h2>
{ctx.gallery([
    ("VW-01", t("From the watchtower, looking south", "Vom Wachturm nach Süden")),
    ("VW-02", t("The square and the town hall", "Der Platz und das Rathaus")),
    ("VW-03", t("Through the west postern", "Durch die Westpforte")),
    ("VW-04", t("The Paladin training yard", "Der Paladin-Übungsplatz")),
    ("VW-05", t("Hunters' Lodge and archery range", "Jägerhütte und Bogenschießplatz")),
    ("VW-06", t("Herbalist's garden and spring shrine", "Kräutergarten und Quellschrein")),
    ("VW-07", t("Elwyn's tower courtyard", "Der Hof von Elwyns Turm")),
    ("VW-08", t("The road out of town", "Die Straße aus der Stadt")),
    ("VW-09", t("The farmstead and fields", "Der Bauernhof und die Felder")),
    ("VW-10", t("From the forest ridge", "Vom Waldkamm")),
], "gallery-2 gallery-169")}""")


def interiors(ctx):
    t = ctx.t
    return section(ctx.gallery([
        ("IT-01", t("The inn taproom", "Die Gaststube")),
        ("IT-02", t("The forge", "Die Schmiede")),
        ("IT-03", t("The council chamber", "Der Ratssaal")),
        ("IT-04", t("Watch room and armoury", "Wachstube und Waffenkammer")),
        ("IT-05", t("A town kitchen and living room", "Küche und Stube eines Stadthauses")),
        ("IT-06", t("Bedroom and attic", "Schlafkammer und Dachboden")),
        ("IT-07", t("The bakery", "Die Bäckerei")),
        ("IT-08", t("The herbalist's workroom", "Die Werkstatt der Kräuterkundigen")),
        ("IT-09", t("The mage tower study", "Die Studierstube im Magierturm")),
        ("IT-10", t("Inside the Hunters' Lodge", "In der Jägerhütte")),
        ("IT-11", t("The barracks", "Die Kaserne")),
        ("IT-12", t("The chapel", "Die Kapelle")),
        ("IT-13", t("The general store", "Der Krämerladen")),
        ("IT-14", t("The inn cellar", "Der Gasthauskeller")),
        ("IT-15", t("The watermill", "Die Wassermühle")),
    ], "gallery-3 gallery-169"))


PAGES = {
    "art/index.html": dict(
        title=("Key Art", "Key Art"), kicker=("Art", "Kunst"),
        lede=("Painted scenes from Elmara and the Wolfwood.", "Gemalte Szenen aus Elmara und dem Wolfwood."),
        banner="KA-08", body=key_art),
    "art/landmarks.html": dict(
        title=("Buildings & Landmarks", "Gebäude & Wahrzeichen"), kicker=("Art", "Kunst"),
        lede=("Every tower, bridge and inn, on a day when something happens there.", "Jeder Turm, jede Brücke und das Gasthaus, an einem Tag, an dem dort etwas passiert."),
        banner=["LAND-PORTAL", "DAY-EVENING"], body=landmarks),
    "art/wolfwood.html": dict(
        title=("Wolfwood & Barrow", "Wolfwood & Hügelgrab"), kicker=("Art", "Kunst"),
        lede=("The old forest, and the tomb beneath the hill.", "Der alte Wald und das Grab unter dem Hügel."),
        banner=["TOMB-LAMPS", "KA-06"], body=wolfwood),
    "art/views.html": dict(
        title=("Views", "Ansichten"), kicker=("Art", "Kunst"),
        lede=("The town from the air and from its streets.", "Die Stadt aus der Luft und aus ihren Gassen."),
        banner="VW-02", body=views),
    "art/interiors.html": dict(
        title=("Interiors", "Innenräume"), kicker=("Art", "Kunst"),
        lede=("Behind the doors you can open.", "Hinter den Türen, die sich öffnen lassen."),
        banner="IT-05", body=interiors),
}
