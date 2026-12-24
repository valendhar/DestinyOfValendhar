"""Art: key art, views and maps, interiors, and a media page that is still to come."""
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


def media(ctx):
    t = ctx.t
    return section(f"""<div class="stub"><p class="kicker">{t("From the engine", "Aus der Engine")}</p>
<h2>{t("Videos are on the DevLog", "Die Videos sind im DevLog")}</h2>
<p>{t("Short videos from Unreal Engine show each system as it is built: the town greybox, quests, jobs and guilds. Polished "
      "screenshots and a trailer will follow here once the vertical slice is playable.",
      "Kurze Videos aus der Unreal Engine zeigen jedes System, während es entsteht: das Greyboxing der Stadt, Quests, Jobs und "
      "Gilden. Fertige Screenshots und ein Trailer folgen hier, sobald die Vertical Slice spielbar ist.")}</p>
<div class="cta-row" style="justify-content:center"><a class="btn btn-gold" href="{ctx.url('devlog/index.html')}">{t("Watch the DevLog", "Zum DevLog")}</a>
<a class="btn btn-ghost" href="{ctx.url('art/index.html')}">{t("See the concept art", "Zur Konzeptkunst")}</a></div></div>""")


PAGES = {
    "art/index.html": dict(
        title=("Key Art", "Key Art"), kicker=("Art", "Kunst"),
        lede=("Painted concept art for Elmara and the Wolfwood.", "Gemalte Konzeptkunst für Elmara und den Wolfwood."),
        banner="KA-08", body=key_art),
    "art/views.html": dict(
        title=("Views", "Ansichten"), kicker=("Art", "Kunst"),
        lede=("The town from the air and from its streets.", "Die Stadt aus der Luft und aus ihren Gassen."),
        banner="VW-02", body=views),
    "art/interiors.html": dict(
        title=("Interiors", "Innenräume"), kicker=("Art", "Kunst"),
        lede=("Behind the doors you can open.", "Hinter den Türen, die sich öffnen lassen."),
        banner="IT-05", body=interiors),
    "media/index.html": dict(
        title=("Media", "Medien"), kicker=("Media", "Medien"),
        lede=("Video and screenshots from the game itself.", "Videos und Screenshots aus dem Spiel selbst."),
        banner="KA-03", body=media),
}
