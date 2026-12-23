"""Characters: the people of Hayn, and the creatures of the Wolfwood."""
from components import T, catalog, quote, section, tags
import nature_data
from people_data import DE_NAME, GROUPS

PEOPLE = [
    ("CH-ROLAND", ("Captain Roland", "Hauptmann Roland"), ("Captain of the watch", "Hauptmann der Wache"),
     ("Town Hall & Watch House", "Rathaus & Wachhaus"),
     ("A tired, decent border captain with too much road to guard and too few people to guard it. He gives you your first "
      "task and most of the ones after it.",
      "Ein müder, anständiger Grenzhauptmann mit zu viel Straße zum Bewachen und zu wenig Leuten dafür. Er gibt dir deine erste "
      "Aufgabe und die meisten danach."),
     ("You can hold a weapon? Good. That puts you ahead of most of my watch.",
      "Du kannst eine Waffe halten? Gut. Damit bist du den meisten meiner Wache voraus.")),
    ("CH-JOST", ("Jost Hermannsohn", "Jost Hermannsohn"), ("Crossbowman of the watch", "Armbrustschütze der Wache"),
     ("South Gate", "Südtor"),
     ("The smith's son, and the first face you see in Hayn. Dry, mocking and loyal, he guards the South Gate with a crossbow and "
      "rides along when the merchant's cart leaves for Frankfurt.",
      "Der Sohn des Schmieds und das erste Gesicht, das du in Hayn siehst. Trocken, spöttisch und treu bewacht er das Südtor mit "
      "einer Armbrust und reitet mit, wenn der Karren des Händlers nach Frankfurt aufbricht."),
     ("Don't salute him, he hates it.", "Salutier nicht vor ihm, das hasst er.")),
    ("CH-BRON", ("Bron", "Bron"), ("Drill master · Paladin guild", "Drillmeister · Paladin-Gilde"),
     ("Barracks & Training Yard", "Kaserne & Übungsplatz"),
     ("Gruff, loud, and right more often than anyone likes. Bron has trained every guard in Hayn.",
      "Barsch, laut und öfter im Recht, als irgendwem lieb ist. Bron hat jede Wache in Hayn ausgebildet."),
     ("Shield up. Again.", "Schild hoch. Nochmal.")),
    ("CH-HAGEN", ("Hagen", "Hagen"), ("Ranger master · Ranger guild", "Rangermeister · Ranger-Gilde"),
     ("Hunters' Lodge", "Jägerhütte"),
     ("Quiet. Hagen knows the Wolfwood better than anyone alive, and was the first to notice the pack changing.",
      "Ruhig. Hagen kennt den Wolfwood besser als jeder andere, und er hat als Erster bemerkt, dass sich das Rudel verändert."),
     ("They're not hungry. That's what worries me.", "Sie sind nicht hungrig. Das macht mir Sorgen.")),
    ("CH-MIRA", ("Mira", "Mira"), ("Herbalist · White Mage guild", "Kräuterkundige · Weißmagier-Gilde"),
     ("Herbalist's House & Spring Shrine", "Kräuterhaus & Quellschrein"),
     ("Warm and practical, and a Shumadii, one of the elf-like people from another world. Mira patches up the town, sells herbs, and teaches healing at the old spring shrine in her garden.",
      "Warmherzig und praktisch, und eine Shumadii vom elfenhaften Volk aus einer anderen Welt. Mira flickt die Stadt zusammen, verkauft Kräuter und lehrt das Heilen am alten Quellschrein in ihrem Garten."),
     ("Sit. Drink this. Then tell me which wolf.", "Setz dich. Trink das. Dann sag mir, welcher Wolf.")),
    ("CH-ELWYN", ("Elwyn", "Elwyn"), ("The mage · Elementalist guild", "Der Magier · Elementaristen-Gilde"),
     ("Elwyn's Tower", "Elwyns Turm"),
     ("A Shumadii, one of the elf-like people from another world, older than anyone in Hayn can remember. Curious and slightly distracted, with candles melted onto stacks of books. The red glow in the tower window at night "
      "is the only magic most townsfolk ever see.",
      "Ein Shumadii aus dem elfenhaften Volk einer anderen Welt, älter, als sich irgendwer in Hayn erinnern kann. Neugierig und etwas zerstreut, mit Kerzen, die auf Bücherstapeln heruntergebrannt sind. Das rote Leuchten im "
      "Turmfenster ist die einzige Magie, die die meisten Stadtbewohner je sehen."),
     ("Ah, a student. Mind the books. And the floor. And that.", "Ah, ein Schüler. Pass auf die Bücher auf. Und den Boden. Und darauf.")),
    ("CH-HALDOR", ("Hermann", "Hermann"), ("The smith", "Der Schmied"), ("The forge", "Die Schmiede"),
     ("Jost's father. Hermann sells weapons and armour, buys pelts, and will teach anyone with five pelts and some iron how to make a pair of bracers.",
      "Josts Vater. Hermann verkauft Waffen und Rüstungen, kauft Felle und bringt jedem, der fünf Felle und etwas Eisen hat, bei, wie man Armschienen macht."),
     ("Pelts. Not scraps. Pelts.", "Felle. Keine Fetzen. Felle.")),
    ("CH-ELFRIEDE", ("Old Elfriede", "Die alte Elfriede"), ("Storekeeper", "Krämerin"), ("General store", "Krämerladen"),
     ("Potions, rope, lamps and bags, on the square. Old Elfriede remembers everyone who ever came through the stones, and she "
      "looks at you a little too long.",
      "Tränke, Seile, Lampen und Taschen, am Platz. Die alte Elfriede erinnert sich an jeden, der je durch die Steine kam, und sie "
      "sieht dich ein wenig zu lange an."),
     ("Bags, bread, bandages. If it's not here, you don't need it.",
      "Taschen, Brot, Verbände. Was es hier nicht gibt, brauchst du nicht.")),
    ("CH-CLOTILDE", ("Clotilde", "Clotilde"), ("Innkeeper", "Wirtin"), ("The Wolf's Rest", "Die Wolfsrast"),
     ("Runs the Wolf's Rest: a bed, a hot stew and a place to come back to. She feeds you first and hears the gossip second.",
      "Führt die Wolfsrast: ein Bett, ein heißer Eintopf und ein Ort, zu dem man zurückkehrt. Sie gibt dir erst zu essen und hört "
      "sich dann den Klatsch an."),
     ("Bed, stew, ale. In that order, if you've any sense.",
      "Bett, Eintopf, Bier. In der Reihenfolge, wenn du Verstand hast.")),
    ("CH-LYVARA", ("Lyvara", "Lyvara"), ("Mender of the Order", "Heilerin des Ordens"),
     ("The barrow beneath the hill", "Das Hügelgrab unter dem Hügel"),
     ("A Shumadii on her way back to Frankfurt from the eastern posts. Cheerful, quick and talkative, and nobody's fool. You "
      "meet her beneath the hill, with her staff at your throat.",
      "Eine Shumadii auf dem Rückweg von den östlichen Posten nach Frankfurt. Fröhlich, schnell und gesprächig, und niemandes "
      "Närrin. Du triffst sie unter dem Hügel, mit ihrem Stab an deiner Kehle."),
     ("Don't move. I've cracked better skulls than yours today.",
      "Keine Bewegung. Ich habe heute schon bessere Schädel als deinen eingeschlagen.")),
]

# each person's own colour, taken from their clothes
COLOUR = {"CH-ROLAND": "#9C3038", "CH-JOST": "#8E3A2E", "CH-BRON": "#7D5A3A", "CH-HAGEN": "#2F6B46", "CH-MIRA": "#5B8A4A", "CH-ELWYN": "#8C2F45",
          "CH-HALDOR": "#6B4A33", "CH-ELFRIEDE": "#5F6B38", "CH-CLOTILDE": "#A2572F", "CH-LYVARA": "#5C6C86"}
FACE = {"CH-HALDOR": "HERMANN"}


def whole(ctx, i, name, role):
    """A small face with name and trade; a click opens the whole person."""
    face = f'{ctx.figure("FACE-" + i, alt=name, link=False)}<b>{name}</b><span>{role}</span>'
    full = next((x for x in (f"CH-{i}-FULL", f"{i}_TURNAROUND") if ctx.has(x)), None)
    return f'<a class="lb" href="{ctx.img_src(full, "full", swap=False)}" data-caption="{name}: {role}">{face}</a>' if full else face


def people(ctx):
    t = ctx.t
    rows = []
    for img, name, role, where, text, line in PEOPLE:
        full = ctx.pick(img + "-FULL-CUT", img + "-FULL", img)
        rows.append(f"""<article class="person" id="{img[3:].lower()}" style="--job:{COLOUR[img]}">
  <div class="person-stage">{ctx.figure(full, alt=T(ctx, name), swap=False, caption=T(ctx, name), show_caption=False)}</div>
  <div class="person-text"><h2>{T(ctx, name)}</h2><p class="person-role">{T(ctx, role)}</p>
  {quote(ctx, line, name)}<p class="big">{T(ctx, text)}</p>{tags(ctx, [where])}
  <div class="person-extra">{ctx.figure("ACT-" + img, caption=T(ctx, name), alt=T(ctx, name), show_caption=False) if ctx.has("ACT-" + img) else ""}</div></div></article>""")
    names = "".join(f'<li><a href="#{i[3:].lower()}">{ctx.figure("FACE-" + FACE.get(i, i[3:]), alt="", link=False)}<b>{T(ctx, n)}</b></a></li>'
                    for i, n, *_ in PEOPLE if ctx.has("FACE-" + FACE.get(i, i[3:])))
    town = ""
    for (key, title), intro, folk in GROUPS:
        cells = "".join(f'<li>{whole(ctx, i, DE_NAME.get(n, n) if ctx.lang == "de" else n, T(ctx, r))}</li>'
                        for i, n, r in folk if ctx.has("FACE-" + i))
        town += f'<div class="sheet-block" id="{key}"><h2>{T(ctx, title)}</h2><p class="lede">{T(ctx, intro)}</p><ul class="faces">{cells}</ul></div>'
    return section(f"""
<p class="lede">{t("Short, grounded and a little dry: the people who run Hayn and send you out of it.",
                   "Kurz, bodenständig und ein wenig trocken: die Leute, die Hayn am Laufen halten und dich hinausschicken.")}</p>
<ul class="faces faces-nav">{names}</ul>
{"".join(rows)}""") + f"""<section class="folk"><div class="wrap section">
<h2 class="folk-title">{t("And everyone else you pass in the street", "Und alle anderen, an denen du auf der Straße vorbeigehst")}</h2>
<p class="lede">{t("Click a face to see the whole person.", "Klick auf ein Gesicht, um die ganze Person zu sehen.")}</p>
{town}</div></section>"""


def shown(ctx, rows):
    """Only what already has a picture."""
    out = []
    for ids, name, line in rows:
        i = next((x for x in ([ids] if isinstance(ids, str) else ids) if ctx.has(x)), None)
        if i:
            out.append((i, name, line))
    return out


def creatures(ctx):
    t = ctx.t

    def group(key, title, intro, rows):
        rows = shown(ctx, rows)
        return (f'<div class="sheet-block" id="{key}"><h2>{T(ctx, title)}</h2><p class="lede">{T(ctx, intro)}</p>{catalog(ctx, rows, "catalog-beasts")}</div>'
                if rows else "")
    day = (group("dangers", ("What you fight in the wood", "Womit du im Wald kämpfst"),
                 ("You can read every one of them: watch the ground, the ears and the teeth.", "Man kann sie alle lesen: Achte auf den Boden, die Ohren und die Zähne."), nature_data.DANGER)
           + group("spirits", ("Small wonders", "Kleine Wunder"),
                   ("Older than the town, and mostly friendly. Keep some bread in your bag.", "Älter als die Stadt und meistens freundlich. Hab immer etwas Brot in der Tasche."), nature_data.SPIRITS)
           + group("wild", ("Wild animals", "Wilde Tiere"),
                   ("Harmless, busy, and the reason the forest never sounds empty.", "Harmlos, beschäftigt und der Grund, warum der Wald nie leer klingt."), nature_data.WILD)
           + group("farm", ("Farm and town", "Hof und Stadt"),
                   ("They live here too.", "Sie wohnen auch hier."), nature_data.FARM))
    night = group("barrow", ("Beneath the hill", "Unter dem Hügel"),
                  ("An old knight's barrow, and the dead who still keep watch in it.", "Das Hügelgrab eines alten Ritters und die Toten, die darin noch immer Wache halten."), nature_data.BARROW)
    return section(day, "beasts") + (f'<section class="night-band is-night"><div class="wrap section">{night}</div></section>' if night else "")


PAGES = {
    "characters/index.html": dict(
        title=("People of Hayn", "Die Leute von Hayn"), kicker=("Characters", "Figuren"),
        lede=("A captain, his gate guard, four guild masters, a smith, a storekeeper, an innkeeper, a Mender from the road, and the town around them.",
              "Ein Hauptmann, sein Torwächter, vier Gildenmeister, ein Schmied, eine Krämerin, eine Wirtin, eine Heilerin von der Straße und die Stadt um sie herum."),
        banner=["PEOPLE-BANNER", "KA-02"], body=people),
    "characters/creatures.html": dict(
        title=("Creatures", "Kreaturen"), kicker=("Characters", "Figuren"),
        lede=("What sings, grazes, glows and bites between Hayn and the hill.",
              "Was zwischen Hayn und dem Hügel singt, grast, leuchtet und beißt."),
        banner=["CREATURES-BANNER", "KA-05"], body=creatures),
}
