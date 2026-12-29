"""Characters: the people of Elmara, and the creatures of the Wolfwood."""
from components import T, catalog, feature, party, quote, section, tags
import nature_data
from held_for_release import held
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
    ("CH-JOST", ("Joren", "Joren"), ("Your oldest friend", "Dein ältester Freund"),
     ("Out with the lamp cart", "Mit dem Lampenkarren unterwegs"),
     ("The smith's son, eighteen, with a crossbow and a joke for every occasion. The worse things get, the more he jokes. You grew up "
      "beside him and his sister Liora until your village burned. When you come home, the two of them have just left for twelve days.",
      "Der Sohn des Schmieds, achtzehn, mit einer Armbrust und einem Witz für jede Lage. Je schlimmer es wird, desto mehr Witze macht er. Du "
      "bist mit ihm und seiner Schwester Liora aufgewachsen, bis euer Dorf brannte. Als du nach Hause kommst, sind die beiden gerade für "
      "zwölf Tage fort."),
     ("I got handsome. It was a long four years, I had time.", "Ich bin hübsch geworden. Vier Jahre sind lang, ich hatte Zeit.")),
    ("CH-LIORA", ("Liora", "Liora"), ("Joren's sister, and Elwyn's pupil", "Jorens Schwester und Elwyns Schülerin"),
     ("Out with the lamp cart", "Mit dem Lampenkarren unterwegs"),
     ("Sixteen, half-Shumadii, with ink and lamp soot on her fingers. Liora repairs the lamps on the town wall. She draws each one with all "
      "its faults and gives it a name. The drawings are not good. The names are.",
      "Sechzehn, halb Shumadii, mit Tinte und Lampenruß an den Fingern. Liora repariert die Lampen auf der Stadtmauer. Sie zeichnet jede "
      "mit all ihren Fehlern und gibt ihr einen Namen. Die Zeichnungen sind nicht gut. Die Namen schon."),
     ("That was already broken.", "Das war vorher schon kaputt.")),
    ("CH-OSRIC", ("Osric", "Osric"), ("Your grandfather", "Dein Großvater"),
     ("At home in Elmara", "Zu Hause in Elmara"),
     ("Seventy and upright, with a walking stick he does not need yet. He peels an apple in a single strip and is cross all day if it "
      "breaks. Ask him a question, and he gives you something to do.",
      "Siebzig und aufrecht, mit einem Gehstock, den er noch nicht braucht. Er schält einen Apfel in einem einzigen Streifen und ärgert "
      "sich den ganzen Tag, wenn der Streifen reißt. Stell ihm eine Frage, und er gibt dir etwas zu tun."),
     ("Fetch the water. Then we'll talk.", "Hol das Wasser. Dann reden wir.")),
    ("CH-BRON", ("Bron", "Bron"), ("Drill master · Paladin guild", "Drillmeister · Paladin-Gilde"),
     ("Barracks & Training Yard", "Kaserne & Übungsplatz"),
     ("Gruff, loud, and right more often than anyone likes. Bron has trained every guard in Elmara.",
      "Barsch, laut und öfter im Recht, als irgendwem lieb ist. Bron hat jede Wache in Elmara ausgebildet."),
     ("Shield up. Again.", "Schild hoch. Nochmal.")),
    ("CH-HAGEN", ("Calder", "Calder"), ("Ranger master · Ranger guild", "Rangermeister · Ranger-Gilde"),
     ("Hunters' Lodge", "Jägerhütte"),
     ("Quiet. Calder knows the Wolfwood better than anyone alive, and was the first to notice the pack changing.",
      "Ruhig. Calder kennt den Wolfwood besser als jeder andere, und er hat als Erster bemerkt, dass sich das Rudel verändert."),
     ("They're not hungry. That's what worries me.", "Sie sind nicht hungrig. Das macht mir Sorgen.")),
    ("CH-MIRA", ("Mira", "Mira"), ("Herbalist · White Mage guild", "Kräuterkundige · Weißmagier-Gilde"),
     ("Herbalist's House & Spring Shrine", "Kräuterhaus & Quellschrein"),
     ("Warm and practical, and a Shumadii, one of the long-lived people of the north. Mira patches up the town, sells herbs, and teaches healing at the old spring shrine in her garden. After forty years she is still the new herbalist.",
      "Warmherzig und praktisch, und eine Shumadii aus dem langlebigen Volk des Nordens. Mira flickt die Stadt zusammen, verkauft Kräuter und lehrt das Heilen am alten Quellschrein in ihrem Garten. Nach vierzig Jahren ist sie noch immer die neue Kräuterfrau."),
     ("Sit. Drink this. Then tell me which wolf.", "Setz dich. Trink das. Dann sag mir, welcher Wolf.")),
    ("CH-ELWYN", ("Elwyn", "Elwyn"), ("The mage · Elementalist guild", "Der Magier · Elementaristen-Gilde"),
     ("Elwyn's Tower", "Elwyns Turm"),
     ("A Shumadii, older than anyone in Elmara can remember. Curious and slightly distracted, with candles melted onto stacks of books. The red glow in the tower window at night "
      "is the only magic most townsfolk ever see.",
      "Ein Shumadii, älter, als sich irgendwer in Elmara erinnern kann. Neugierig und etwas zerstreut, mit Kerzen, die auf Bücherstapeln heruntergebrannt sind. Das rote Leuchten im "
      "Turmfenster ist die einzige Magie, die die meisten Stadtbewohner je sehen."),
     ("Ah, a student. Mind the books. And the floor. And that.", "Ah, ein Schüler. Pass auf die Bücher auf. Und den Boden. Und darauf.")),
    ("CH-HALDOR", ("Harlan", "Harlan"), ("The smith", "Der Schmied"), ("The forge", "Die Schmiede"),
     ("Father of Joren and Liora. Harlan sells weapons and armour, buys pelts, and will teach anyone with five pelts and some iron how to make a pair of bracers.",
      "Der Vater von Joren und Liora. Harlan verkauft Waffen und Rüstungen, kauft Felle und bringt jedem, der fünf Felle und etwas Eisen hat, bei, wie man Armschienen macht."),
     ("Pelts. Not scraps. Pelts.", "Felle. Keine Fetzen. Felle.")),
    ("CH-ELFRIEDE", ("Old Elfrida", "Die alte Elfrida"), ("Storekeeper", "Krämerin"), ("General store", "Krämerladen"),
     ("Potions, rope, lamps and bags, on the square. Old Elfrida sells you what you need, which is not always what "
      "you asked for.",
      "Tränke, Seile, Lampen und Taschen, am Platz. Die alte Elfrida verkauft dir, was du brauchst, und das ist nicht immer "
      "das, wonach du gefragt hast."),
     ("Bags, bread, bandages. If it's not here, you don't need it.",
      "Taschen, Brot, Verbände. Was es hier nicht gibt, brauchst du nicht.")),
    ("CH-CLOTILDE", ("Clotilde", "Clotilde"), ("Innkeeper", "Wirtin"), ("The Wolf's Rest", "Die Wolfsrast"),
     ("Runs the Wolf's Rest: a bed, a hot stew and a place to come back to. She feeds you first and hears the gossip second.",
      "Führt die Wolfsrast: ein Bett, ein heißer Eintopf und ein Ort, zu dem man zurückkehrt. Sie gibt dir erst zu essen und hört "
      "sich dann den Klatsch an."),
     ("Bed, stew, ale. In that order, if you've any sense.",
      "Bett, Eintopf, Bier. In der Reihenfolge, wenn du Verstand hast.")),
    ("CH-LYVARA", ("Lyvara", "Lyvara"), ("Priestess and healer of the Temple of Arcadhos", "Priesterin und Heilerin des Tempels des Arcadhos"),
     ("The barrow beneath the hill", "Das Hügelgrab unter dem Hügel"),
     ("Half-Shumadii, grown up in the Temple in Illyron among old people and older books. She walks alone from tomb to tomb, "
      "talks to the graves about the weather, and can use that staff. She is the one who breaks the amber and catches you.",
      "Halb Shumadii, aufgewachsen im Tempel in Illyron unter alten Leuten und noch älteren Büchern. Sie geht allein von Grab zu Grab, "
      "erzählt den Toten vom Wetter und kann mit diesem Stab umgehen. Sie ist es, die den Bernstein zerbricht und dich auffängt."),
     ("Good. You're breathing. That's the hard part, the rest is walking.",
      "Gut. Du atmest. Das war der schwere Teil, der Rest ist Laufen.")),
]

# each person's own colour, taken from their clothes
COLOUR = {"CH-ROLAND": "#9C3038", "CH-JOST": "#8E3A2E", "CH-LIORA": "#4F6488", "CH-OSRIC": "#3F5B45", "CH-BRON": "#7D5A3A", "CH-HAGEN": "#2F6B46", "CH-MIRA": "#5B8A4A", "CH-ELWYN": "#8C2F45",
          "CH-HALDOR": "#6B4A33", "CH-ELFRIEDE": "#5F6B38", "CH-CLOTILDE": "#A2572F", "CH-LYVARA": "#5C6C86"}
FACE = {"CH-HALDOR": "HERMANN"}


def whole(ctx, i, name, role):
    """A small face with name and trade; a click opens the whole person."""
    face = f'{ctx.figure("FACE-" + i, alt=name, link=False)}<b>{name}</b><span>{role}</span>'
    full = next((x for x in (f"CH-{i}-FULL",) if ctx.has(x)), None)
    return f'<a class="lb" href="{ctx.img_src(full, "full", swap=False)}" data-caption="{name}: {role}">{face}</a>' if full else face


def people(ctx):
    t = ctx.t
    rows = []
    for img, name, role, where, text, line in PEOPLE:
        full = ctx.pick(img + "-FULL-CUT", img + "-FULL", img)
        if not ctx.has(full):
            continue
        rows.append(f"""<article class="person" id="{img[3:].lower()}" style="--job:{COLOUR[img]}">
  <div class="person-stage">{ctx.figure(full, alt=T(ctx, name), swap=False, caption=T(ctx, name), show_caption=False)}</div>
  <div class="person-text"><h2>{T(ctx, name)}</h2><p class="person-role">{T(ctx, role)}</p>
  {quote(ctx, line, name)}<p class="big">{T(ctx, text)}</p>{tags(ctx, [where])}
  <div class="person-extra">{ctx.figure("ACT-" + img, caption=T(ctx, name), alt=T(ctx, name), show_caption=False) if ctx.has("ACT-" + img) else ""}</div></div></article>""")
    names = party(ctx, t("The people of Elmara", "Die Leute von Elmara"), [
        dict(href=f"#{i[3:].lower()}", img="FACE-" + FACE.get(i, i[3:]), name=T(ctx, n), colour=COLOUR[i],
             rows=[(t("Who", "Wer"), T(ctx, r)), (t("Where you meet them", "Wo du sie triffst"), T(ctx, w))])
        for i, n, r, w, *_ in PEOPLE if ctx.has("FACE-" + FACE.get(i, i[3:]))], "party-people")
    town = ""
    for (key, title), intro, folk in GROUPS:
        cells = "".join(f'<li>{whole(ctx, i, DE_NAME.get(n, n) if ctx.lang == "de" else n, T(ctx, r))}</li>'
                        for i, n, r in folk if ctx.has("FACE-" + i))
        town += f'<div class="sheet-block" id="{key}"><h2>{T(ctx, title)}</h2><p class="lede">{T(ctx, intro)}</p><ul class="faces">{cells}</ul></div>'
    column = feature(ctx, "NP-11", ("From the border villages", "Aus den Grenzdörfern"), ("Two hundred people at the gate", "Zweihundert Menschen am Tor"), [
        ("Hanna drove the last cart alone and speaks for everyone behind her. Old Wick has lost everything except his opinion. Goodman Farrow is "
         "a miller without a mill.",
         "Hanna hat den letzten Karren allein gelenkt und spricht für alle, die hinter ihr kommen. Der alte Wick hat alles verloren außer seiner "
         "Meinung. Gevatter Farrow ist ein Müller ohne Mühle."),
        ("Pell and Posy are twins, eight years old. They were on the cart that came without a driver.",
         "Pell und Posy sind Zwillinge, acht Jahre alt. Sie saßen auf dem Karren, der ohne Kutscher ankam.")]) if ctx.has("NP-11") else ""
    return section(f"""
<p class="lede">{t("Short, grounded and a little dry: the people who run Elmara and send you out of it.",
                   "Kurz, bodenständig und ein wenig trocken: die Leute, die Elmara am Laufen halten und dich hinausschicken.")}</p>
{names}
{"".join(rows)}""") + f"""<section class="folk"><div class="wrap section">
<h2 class="folk-title">{t("And everyone else you pass in the street", "Und alle anderen, an denen du auf der Straße vorbeigehst")}</h2>
{town}{column and f'<div style="margin-top:88px">{column}</div>'}</div></section>"""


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
    # the groups after "neighbours" have only sheets so far; each shows up again as soon as one of its pictures is not a sheet
    day = (group("dangers", ("What you fight in the wood", "Womit du im Wald kämpfst"),
                 ("You can read every one of them: watch the ground, the ears and the teeth.", "Man kann sie alle lesen: Achte auf den Boden, die Ohren und die Zähne."), nature_data.DANGER)
           + group("neighbours", ("Everyone else who lives here", "Wer hier sonst noch wohnt"),
                   ("Mostly friendly. Keep some bread in your bag.", "Meistens freundlich. Hab immer etwas Brot in der Tasche."), nature_data.NEIGHBOURS)
           + group("spirits", ("Small wonders", "Kleine Wunder"),
                   ("Older than the town, and mostly friendly. Keep some bread in your bag.", "Älter als die Stadt und meistens freundlich. Hab immer etwas Brot in der Tasche."), nature_data.SPIRITS)
           + group("wild", ("Wild animals", "Wilde Tiere"),
                   ("Harmless, busy, and the reason the forest never sounds empty.", "Harmlos, beschäftigt und der Grund, warum der Wald nie leer klingt."), nature_data.WILD)
           + group("farm", ("Farm and town", "Hof und Stadt"),
                   ("They live here too.", "Sie wohnen auch hier."), nature_data.FARM))
    night = group("barrow", ("Beneath the hill", "Unter dem Hügel"),
                  ("The tomb of Ulfar, who stood beside a hero, and the dead who still keep watch in it.", "Das Grab von Ulfar, der einem Helden zur Seite stand, und die Toten, die darin noch immer Wache halten."), nature_data.BARROW)
    return section(day, "beasts") + (f'<section class="night-band is-night"><div class="wrap section">{night}</div></section>' if night else "")


PAGES = {
    "characters/index.html": dict(
        title=("People of Elmara", "Die Leute von Elmara"), kicker=("Characters", "Figuren"),
        lede=("A captain, two old friends, a grandfather who keeps something back, four guild masters, a smith, a storekeeper, an innkeeper, "
              "a healer from Illyron, and the town around them.",
              "Ein Hauptmann, zwei alte Freunde, ein Großvater, der etwas verschweigt, vier Gildenmeister, ein Schmied, eine Krämerin, eine "
              "Wirtin, eine Heilerin aus Illyron und die Stadt um sie herum.") if not held("CH-LIORA-FULL") else
             ("A captain, an old friend, four guild masters, a smith, a storekeeper, an innkeeper, a healer from Illyron, and the town around them.",
              "Ein Hauptmann, ein alter Freund, vier Gildenmeister, ein Schmied, eine Krämerin, eine Wirtin, eine Heilerin aus Illyron und die Stadt um sie herum."),
        banner=["PEOPLE-BANNER", "KA-02"], body=people),
    "characters/creatures.html": dict(
        title=("Creatures", "Kreaturen"), kicker=("Characters", "Figuren"),
        lede=("What sings, grazes, glows and bites between Elmara and the hill.",
              "Was zwischen Elmara und dem Hügel singt, grast, leuchtet und beißt."),
        banner=["CREATURES-BANNER", "KA-05"], body=creatures),
}
