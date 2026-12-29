"""World: Valendhar, Elmara, the Wolfwood, the road to Illyron."""
from components import facts, feature, modes, quote, section, table


def if_pic(ctx, img, *args, **kw):
    """A feature that only appears once its picture is there; before that the page is complete without it."""
    return feature(ctx, img, *args, **kw) if ctx.has(img) else ""


def shots(ctx, items, cls="gallery-2 gallery-169", style="margin:-32px 0 88px"):
    """A gallery of the pictures that exist; nothing at all when there is none."""
    made = [(i, ctx.t(*c)) for i, c in items if ctx.has(i)]
    return f'<div style="{style}">{ctx.gallery(made, cls)}</div>' if made else ""


def pair(ctx, a, b):
    """Two pictures that only come together, so that a gallery of two columns never gets a hole."""
    return [a, b] if ctx.has(a[0]) and ctx.has(b[0]) else []


def wide(ctx, img, caption, style="margin:-32px 0 88px"):
    """One picture across the whole page, if it is there."""
    return f'<div style="{style}">{ctx.figure(img, ctx.t(*caption))}</div>' if ctx.has(img) else ""


def world_map(ctx):
    """The map with its names in the page language, as wide as the page."""
    t, img = ctx.t, f"MAP-VALENDHAR-{ctx.lang.upper()}"
    if not ctx.has(img):
        return ""
    title = t("The map of Valendhar", "Die Karte von Valendhar")
    lede = t("Arcadhia lies in the west, the Shardlands lie in the east, and Elmara is the last town before the land in between. Click the map to look closer.",
             "Arcadhia liegt im Westen, die Scherbenlande liegen im Osten, und Elmara ist die letzte Stadt vor dem Land dazwischen. Klick auf die Karte, um sie größer zu sehen.")
    return (f'<h2>{title}</h2><p class="lede" style="margin-bottom:28px">{lede}</p>'
            f'<div style="margin-bottom:88px">{ctx.figure(img, title, show_caption=False)}</div>')

def valendhar(ctx):
    t = ctx.t
    return section(f"""
<div class="intro" style="margin-bottom:80px">
  <div class="prose">
    <p class="big">{t("Valendhar is a world of its own, with two moons. Selvar is large and pale gold. Helgard is small and dark, and a "
                      "thin ring of silver light lies around it. People say the ring keeps something in. Lately it has begun to flicker.",
                      "Valendhar ist eine eigene Welt mit zwei Monden. Selvar ist groß und blassgolden. Helgard ist klein und dunkel, und um "
                      "ihn liegt ein dünner Ring aus silbernem Licht. Die Leute sagen, der Ring halte etwas fest. Seit Kurzem flackert er.")}</p>
    <p>{t("Under these moons lie deep forests, walled towns and roads that are older than anyone who uses them. The magic here is no "
          "gift and no blessing. It lives in everything that grows, and in very old trees it hardens into amber. Everybody uses it, "
          "from the night watchman to the King.",
          "Unter diesen Monden liegen tiefe Wälder, ummauerte Städte und Straßen, die älter sind als alle, die sie benutzen. Die Magie "
          "ist hier keine Gabe und kein Segen. Sie steckt in allem, was wächst, und in sehr alten Bäumen wird sie hart und zu "
          "Bernstein. Jeder benutzt sie, vom Nachtwächter bis zum König.")}</p>
  </div>
  {facts(ctx, [
      (("The world", "Die Welt"), ("Valendhar, under two moons", "Valendhar, unter zwei Monden")),
      (("The year", "Das Jahr"), ("1769", "1769")),
      (("The kingdom", "Das Königreich"), ("Arcadhia, under King Aldren", "Arcadhia, unter König Aldren")),
      (("Capital", "Hauptstadt"), ("Askadhar, a port on the west coast", "Askadhar, eine Hafenstadt an der Westküste")),
      (("Magic", "Magie"), ("Vael, the energy in all living things, kept in amber", "Vael, die Kraft in allem Lebendigen, gespeichert in Bernstein")),
      (("You begin in", "Du beginnst in"), ("Elmara, a border town at the edge of the Wolfwood", "Elmara, einer Grenzstadt am Rand des Wolfwoods")),
  ])}
</div>
{if_pic(ctx, "PLACE-L02", ("The sky", "Der Himmel"), ("Two moons over Elmara", "Zwei Monde über Elmara"), [
    ("On a clear night you can see them both from the hill above the town. Selvar is bright enough to walk home by. Helgard you have to look "
     "for: a small dark disc with a line of silver around it.",
     "In einer klaren Nacht siehst du vom Hügel über der Stadt alle beide. Selvar ist hell genug für den Heimweg. Helgard musst du suchen: "
     "eine kleine dunkle Scheibe mit einem Strich Silber darum."),
    ("Watch that line for long enough, and for a moment it is gone. The old people say it never used to do that.",
     "Schau lange genug auf diesen Strich, und für einen Moment ist er weg. Die Alten sagen, das habe er früher nie getan.")])}
{world_map(ctx)}
{feature(ctx, ("NP-12", "LIFE-ROOFS"), ("The peoples", "Die Völker"), ("Everybody came from somewhere else", "Alle kamen von woanders her"), [
    ("Very long ago this land belonged to the Aldhar, who had wings. They fetched other peoples from other worlds to work for them. "
     "Then they fell out over whether to let them go, and went to war with each other. When it was over, the slaves were free and the "
     "winged people were gone.",
     "Vor sehr langer Zeit gehörte dieses Land den Aldhar, und die hatten Flügel. Sie holten andere Völker aus anderen Welten, damit "
     "diese für sie arbeiteten. Dann stritten sie darüber, ob man sie freilassen sollte, und führten Krieg gegeneinander. Als er "
     "vorbei war, waren die Sklaven frei und die Geflügelten fort."),
    ("So nobody can say that this was always theirs, although everybody does.",
     "Darum kann niemand sagen, das hier habe schon immer ihm gehört, auch wenn es alle tun.")])}
{modes(ctx, [
    (("Everywhere", "Überall"), ("Humans", "Menschen"),
     ("The largest people, and the least sure where they came from. Quick to settle, quicker to quarrel, and good at making a home out of nothing.",
      "Das größte Volk, und das unsicherste, wenn man fragt, woher es kommt. Schnell sesshaft, noch schneller im Streit und gut darin, aus nichts ein Zuhause zu machen.")),
    (("The north", "Der Norden"), ("Shumadii", "Shumadii"),
     ("Tall, with pointed ears and several hundred years to live. A sworn word counts more for them than a law. In Elmara, Mira has been the new herbalist for forty years.",
      "Groß, mit spitzen Ohren und mehreren Hundert Jahren Lebenszeit. Ein geschworenes Wort zählt für sie mehr als ein Gesetz. In Elmara ist Mira seit vierzig Jahren die neue Kräuterfrau.")),
    (("The Weeping Wood", "Der Weinende Wald"), ("Caithians", "Caithianer"),
     ("Cat ears, a long tail, and better hearing than you would like. Most of them live high up in the oldest trees there are. A few have found that a town has roofs.",
      "Katzenohren, ein langer Schwanz und ein besseres Gehör, als dir lieb ist. Die meisten leben hoch oben in den ältesten Bäumen, die es gibt. Ein paar haben entdeckt, dass eine Stadt Dächer hat.")),
    (("The Shardlands", "Die Scherbenlande"), ("Dharcons", "Dharconen"),
     ("Broad, tough people with small horns. After the old war they were left with the worst land, broken and poisoned. For thirty years now they have been the enemy.",
      "Ein breites, zähes Volk mit kleinen Hörnern. Nach dem alten Krieg blieb ihnen das schlechteste Land, zerbrochen und vergiftet. Seit dreißig Jahren sind sie der Feind.")),
    (("Gone", "Fort"), ("Aldhar", "Aldhar"),
     ("The winged people who once owned all of this. Their ruins still stand, with doors that are far too high and towers without stairs.",
      "Das geflügelte Volk, dem das alles einmal gehörte. Seine Ruinen stehen noch, mit viel zu hohen Türen und Türmen ohne Treppen.")),
    (("In between", "Dazwischen"), ("Children of two peoples", "Kinder zweier Völker"),
     ("Liora and Lyvara are half-Shumadii. They belong to both sides, and both sides like to ask them when they will decide.",
      "Liora und Lyvara sind halb Shumadii. Sie gehören zu beiden Seiten, und beide Seiten fragen gern, wann sie sich entscheiden.")),
])}
{shots(ctx, [
    ("PLACE-L10", ("The Weeping Wood, where amber runs down the oldest trees like tears", "Der Weinende Wald, wo der Bernstein wie Tränen an den ältesten Bäumen herabläuft")),
    ("PLACE-L11", ("The Shardlands: floating rock, black glass, and somebody's vegetable garden", "Die Scherbenlande: schwebender Fels, schwarzes Glas, und jemand hat hier einen Gemüsegarten")),
], style="margin-top:28px")}
<div style="margin-top:88px">
{feature(ctx, "LIFE-LESSON", ("Magic", "Magie"), ("Amber and vael", "Bernstein und Vael"), [
    ("Vael is the energy in every living thing. Where it gathers, in very old trees and deep in the earth, it hardens into amber. Set a "
     "piece of it into a flat metal case, and it does one thing well: a ward, a cut, a healing. That is an Artifact. When the amber is "
     "used up, it turns grey.",
     "Vael ist die Kraft in allem, was lebt. Wo sie sich sammelt, in sehr alten Bäumen und tief in der Erde, wird sie hart und zu "
     "Bernstein. Setzt man ein Stück davon in eine flache Metallhülle, kann es genau eine Sache gut: schützen, schneiden, heilen. Das "
     "ist ein Artefakt. Ist der Bernstein verbraucht, wird er grau."),
    ("The most important amber hangs in plain iron lanterns. A ward lamp keeps away whatever is not mortal: shades, the walking dead "
     "and worse. Wolves and bandits walk straight past it.",
     "Der wichtigste Bernstein hängt in schlichten Eisenlaternen. Eine Schutzlampe hält alles fern, was nicht sterblich ist: Schatten, "
     "wandelnde Tote und Schlimmeres. Wölfe und Banditen gehen einfach daran vorbei.")],
    flip=True)}
{shots(ctx, [
    ("OBJ-O01", ("Raw amber as it comes out of a brook, and a piece worn on a cord", "Roher Bernstein, wie er aus einem Bach kommt, und ein Stück an einer Schnur")),
    ("OBJ-O02", ("Ward lamps: one burns, one is dying, one is spent. The big one hangs on the wall", "Schutzlampen: Eine brennt, eine erlischt, eine ist verbraucht. Die große hängt an der Mauer")),
])}
{feature(ctx, "RD-01", ("The kingdom", "Das Königreich"), ("Arcadhia", "Arcadhia"), [
    ("Arcadhia is a kingdom of proud regions that were united about three hundred years ago and still mention it. King Aldren is about "
     "twenty. The border war he inherited is thirty.",
     "Arcadhia ist ein Königreich aus stolzen Regionen, die vor etwa dreihundert Jahren vereint wurden und das bis heute erwähnen. König "
     "Aldren ist etwa zwanzig. Der Grenzkrieg, den er geerbt hat, ist dreißig."),
    ("The King lives in Askadhar, a white port on the west coast with a light in every window. You will see it in the full game. Until "
     "then you have to take our word for it.",
     "Der König lebt in Askadhar, einer weißen Hafenstadt an der Westküste mit Licht in jedem Fenster. Du siehst sie im ganzen Spiel. "
     "Bis dahin musst du es uns einfach glauben.")])}
{feature(ctx, ("PLACE-L05", "OH-GATE"), ("The city", "Die Stadt"), ("Illyron on the Verrin", "Illyron am Verrin"), [
    ("Illyron is the big trading city between the border and the coast. A long stone bridge crosses the river Verrin to the Southbank "
     "quarter. Highest of all stands the Temple of Arcadhos, a round hall of pale stone with a roof like two folded wings. It honours a "
     "hero, and nobody prays there.",
     "Illyron ist die große Handelsstadt zwischen Grenze und Küste. Eine lange Steinbrücke führt über den Fluss Verrin ans Südufer. Am "
     "höchsten steht der Tempel des Arcadhos, eine runde Halle aus hellem Stein mit einem Dach wie zwei gefaltete Flügel. Er ehrt "
     "einen Helden, und gebetet wird dort nicht."),
    ("A wide ring of earth walls and hedges, the Ramparts, guards the land around the city. The vertical slice ends on the last hill "
     "before the river, at the Southbank Watchtower.",
     "Ein weiter Ring aus Erdwällen und Hecken, die Landwehr, schützt das Land um die Stadt. Die Vertical Slice endet auf dem letzten "
     "Hügel vor dem Fluss, am Wachturm am Südufer.")], flip=True)}
{shots(ctx, [
    ("PLACE-L06", ("Inside the Temple. The glass is dull from all the hands of people who made a wish", "Im Tempel. Das Glas ist matt von den Händen all derer, die sich hier etwas gewünscht haben")),
    ("STORY-S16", ("From the Southbank Watchtower you see the bridge, the river and the whole city", "Vom Wachturm am Südufer siehst du die Brücke, den Fluss und die ganze Stadt")),
])}
{feature(ctx, "KA-03", ("Old roads", "Alte Wege"), ("The Rune Portals", "Die Runenportale"), [
    ("Beside some of the old roads stand round stone platforms with faint blue glyphs, and above each one floats a rough block of stone. "
     "People say the winged ones built them. Only a few still work.",
     "Neben manchen alten Straßen stehen runde Steinplattformen mit schwach blauen Glyphen, und über jeder schwebt ein grober "
     "Steinblock. Die Leute sagen, die Geflügelten hätten sie gebaut. Nur wenige funktionieren noch."),
    ("The one outside Elmara is dark most of the time. When it lights up, somebody has come from Cortona or Ilvaren. Your own way home "
     "is on foot.",
     "Das Portal vor Elmara ist die meiste Zeit dunkel. Wenn es aufleuchtet, kommt jemand aus Cortona oder Ilvaren. Du selbst kommst zu "
     "Fuß nach Hause.")])}
</div>
<h2 style="margin-top:56px">{t("Three places to begin", "Drei Orte für den Anfang")}</h2>
<p class="lede" style="margin-bottom:28px">{t("In the full game your job decides where your story starts. The vertical slice begins in Elmara.",
                                              "Im ganzen Spiel entscheidet dein Job, wo deine Geschichte beginnt. Die Vertical Slice beginnt in Elmara.")}</p>
{modes(ctx, [
    (("The border", "Die Grenze"), ("Elmara", "Elmara"),
     ("A walled town of woodcutters, hunters and craftspeople. Home of the Paladin, the Ranger, the White Mage and the Elementalist.",
      "Eine ummauerte Stadt der Holzfäller, Jäger und Handwerker. Heimat von Paladin, Ranger, Weißmagier und Elementarist.")),
    (("The League", "Der Bund"), ("Cortona", "Cortona"),
     ("A sun-coloured city of duellists, bankers and free companies. It does not belong to the kingdom and says so often.",
      "Eine sonnenfarbene Stadt der Duellanten, Bankiers und freien Kompanien. Sie gehört nicht zum Königreich und sagt das oft.")),
    (("The Shumadii", "Die Shumadii"), ("Ilvaren", "Ilvaren"),
     ("A harbour of tall timber halls between mountains and cold water. They forgive slowly there and forget nobody.",
      "Ein Hafen mit hohen Holzhallen zwischen Bergen und kaltem Wasser. Dort verzeiht man langsam und vergisst niemanden.")),
])}
{shots(ctx, [
    ("PLACE-L08", ("Cortona: a greeting in the duelling court, and the bets are already placed", "Cortona: der Gruß im Duellhof, und die Wetten sind schon abgeschlossen")),
    ("PLACE-L09", ("Ilvaren, below the glacier", "Ilvaren, unter dem Gletscher")),
], style="margin-top:28px")}
<h2 style="margin-top:88px">{t("What people believe", "Was die Leute glauben")}</h2>
<div class="prose">
  <p>{t("This is read aloud in every village chapel, and most children can say it backwards:",
        "Das wird in jeder Dorfkapelle vorgelesen, und die meisten Kinder können es rückwärts aufsagen:")}</p>
  {quote(ctx, ("The Sun gave the light to everybody. Her winged children were to share it out. Half of them shared, and half of them kept it. "
               "So she shut the second half into the small moon and laid a ring around it. Be glad of the ring, and share your light.",
               "Die Sonne gab das Licht allen. Ihre geflügelten Kinder sollten es austeilen. Die eine Hälfte teilte, und die andere behielt es. "
               "Da sperrte sie diese Hälfte in den kleinen Mond und legte einen Ring darum. Seid froh über den Ring, und teilt euer Licht."),
         ("The sermon of the Sun and the Two Courts", "Die Predigt von der Sonne und den Zwei Höfen"))}
  <p>{t("The Sun herself never says a word. On the bright moon lives her good court: Ismere the Lampbearer, Corrun the Shieldbearer and "
        "Avelle the Sower. The three of the dark court are painted small, at the very bottom of the chapel wall, and children are told to be "
        "good because of them. Whether any of it is true, nobody knows.",
        "Die Sonne selbst sagt nie ein Wort. Auf dem hellen Mond lebt ihr guter Hof: Ismere die Lampenträgerin, Corrun der Schildträger und "
        "Avelle die Säerin. Die drei vom dunklen Hof sind klein ganz unten an die Kapellenwand gemalt, und ihretwegen sollen Kinder brav "
        "sein. Ob irgendetwas davon stimmt, weiß niemand.")}</p>
</div>
{shots(ctx, [
    ("SIGN-Z01", ("The sign of the Church of the Sun, with the two moons below it", "Das Zeichen der Kirche der Sonne, darunter die zwei Monde")),
    ("SIGN-Z02", ("The sign of the Temple of Arcadhos: a single silver wing", "Das Zeichen des Tempels des Arcadhos: ein einzelner silberner Flügel")),
], style="margin-top:40px")}
<h2 style="margin-top:88px">{t("Explore", "Erkunden")}</h2>
{modes(ctx, [
    (("The town", "Die Stadt"), (f'<a href="{ctx.url("world/elmara.html")}">Elmara</a>',) * 2,
     ("Half-timbered houses, four guilds, a forge, an inn and a captain with too few people.",
      "Fachwerkhäuser, vier Gilden, eine Schmiede, ein Gasthaus und ein Hauptmann mit zu wenig Leuten.")),
    (("The forest", "Der Wald"), (f'<a href="{ctx.url("world/wolfwood.html")}">{t("The Wolfwood", "Der Wolfwood")}</a>',) * 2,
     ("From sunny meadow to the wolf den, each part darker than the last.",
      "Von der sonnigen Wiese bis zum Wolfsbau, jeder Teil dunkler als der vorige.")),
    (("The road", "Die Straße"), (f'<a href="{ctx.url("world/road.html")}">{t("The Road to Illyron", "Die Straße nach Illyron")}</a>',) * 2,
     ("A milestone, a stone bridge, an ambush, and a tomb under a hill.",
      "Ein Meilenstein, eine Steinbrücke, ein Hinterhalt und ein Grab unter einem Hügel.")),
])}""")


def day_block(ctx):
    from components import daytime
    d = daytime(ctx, [("ACT-KA-01", ("Midday", "Mittag")), ("DAY-MORNING", ("Morning", "Morgen")), ("DAY-EVENING", ("Evening", "Abend")), ("DAY-NIGHT", ("Night", "Nacht")),
                      ("DAY-SPRING", ("Spring", "Frühling")), ("DAY-WINTER", ("Winter", "Winter"))], ("The main street of Elmara", "Die Hauptgasse von Elmara"))
    return f"""<div class="day-block"><h2>{ctx.t("The same street, all day and all year", "Dieselbe Gasse, den ganzen Tag und das ganze Jahr")}</h2>
<p class="lede">{ctx.t("The town keeps its own hours. Stalls open, lamps are lit, and snow stays on the roofs until somebody sweeps it off.",
                       "Die Stadt hat ihren eigenen Takt. Stände öffnen, Lampen werden angezündet, und der Schnee bleibt auf den Dächern, bis ihn jemand fegt.")}</p>{d}</div>""" if d else ""


def elmara(ctx):
    t = ctx.t
    return section(f"""
<div class="intro" style="margin-bottom:80px">
  <div class="prose">
    <p class="big">{t("An old border town at the edge of the Wolfwood, with half-timbered houses behind an oval stone wall. Elmara is older "
                      "than the kingdom it belongs to. It is warm, stubborn and a little smoky, and everybody knows everybody's business and calls it concern.",
                      "Eine alte Grenzstadt am Rand des Wolfwoods, mit Fachwerkhäusern hinter einer ovalen Steinmauer. Elmara ist älter als "
                      "das Königreich, zu dem es gehört. Es ist warm, stur und ein wenig verraucht, und jeder weiß alles über jeden und nennt das Anteilnahme.")}</p>
    <p>{t("Black and oxblood-red beams over off-white lime plaster. Steep red tile roofs with moss, jettied upper floors on carved "
          "brackets, geraniums in the window boxes, firewood stacked under every eave. Every facade has something leaning on it, "
          "hanging off it or stacked against it.",
          "Schwarze und ochsenblutrote Balken über gebrochen weißem Kalkputz. Steile rote Ziegeldächer mit Moos, vorkragende "
          "Obergeschosse auf geschnitzten Knaggen, Geranien in den Blumenkästen, Brennholz unter jedem Dachvorsprung. An jeder "
          "Fassade lehnt, hängt oder stapelt sich etwas.")}</p>
  </div>
  {facts(ctx, [
      (("Size", "Größe"), ("Wall about 190 × 170 m", "Mauer etwa 190 × 170 m")),
      (("Gates", "Tore"), ("Two main gates, south and north, and small gates west and east", "Zwei Haupttore im Süden und Norden, dazu kleine Tore im Westen und Osten")),
      (("Landmarks", "Wahrzeichen"), ("Town hall, inn, chapel of the Sun, Elwyn's tower, watchtower", "Rathaus, Gasthaus, Kapelle der Sonne, Elwyns Turm, Wachturm")),
      (("Lives on", "Lebt von"), ("Timber, fields and the road to Illyron", "Holz, Feldern und der Straße nach Illyron")),
  ])}
</div>
{feature(ctx, "KA-01", ("The main street", "Die Hauptgasse"), ("Up the hill to the square", "Den Hügel hinauf zum Platz"), [
    ("From the South Gate a cobbled street climbs gently north. It bends a little on the way, so the square reveals itself "
     "rather than appearing at the end of a corridor. The forge glows on the left.",
     "Vom Südtor steigt eine gepflasterte Gasse sanft nach Norden an. Unterwegs biegt sie leicht ab, sodass sich der Platz erst "
     "nach und nach zeigt, statt am Ende eines Korridors zu stehen. Links glüht die Schmiede.")])}
{day_block(ctx)}
{feature(ctx, "VL-02", ("The wall", "Die Mauer"), ("Keep the lamp", "Hüte die Lampe"), [
    ("Twelve ward lamps burn on the town wall, each with a piece of real amber behind the glass. They keep out what is not mortal. Four "
     "times a year a cart brings new amber, and lately that has not been enough.",
     "Auf der Stadtmauer brennen zwölf Schutzlampen, jede mit einem Stück echtem Bernstein hinter dem Glas. Sie halten fern, was nicht "
     "sterblich ist. Viermal im Jahr bringt ein Karren neuen Bernstein, und seit Kurzem reicht das nicht mehr."),
    ("When a lamp is spent, its amber is grey as ash. Elmara does not throw it away. It goes on a shelf in the chapel of the Sun, beside the "
     "name of somebody it once burned for. The shelves are nearly full.",
     "Ist eine Lampe verbraucht, ist ihr Bernstein grau wie Asche. Elmara wirft sie nicht weg. Sie kommt in der Kapelle der Sonne auf ein "
     "Regal, neben den Namen eines Menschen, für den sie einmal gebrannt hat. Die Regale sind fast voll.")], flip=True)}
{feature(ctx, "HOME-GUILDS", ("The guilds", "Die Gilden"), ("Four guilds, four marks", "Vier Gilden, vier Zeichen"), [
    ("Paladins, Rangers, White Mages and Elementalists each have a house, a master and an opinion. They respect each other and agree on "
     "nothing.",
     "Paladine, Ranger, Weißmagier und Elementaristen haben jeweils ein Haus, einen Meister und eine Meinung. Sie achten einander und sind "
     "sich in nichts einig."),
    ("Every guild has its own mark, scratched into wood. Four marks side by side on a gatepost mean peace between all four. Hardly anyone in "
     "town has ever seen that.",
     "Jede Gilde hat ihr eigenes Zeichen, das man in Holz ritzt. Vier Zeichen nebeneinander auf einem Torpfosten bedeuten Frieden zwischen "
     "allen vieren. Das hat in der Stadt kaum jemand je gesehen.")],
    extra=ctx.figure("SIGN-Z03", t("Paladins, Rangers, White Mages, Elementalists", "Paladine, Ranger, Weißmagier, Elementaristen")) if ctx.has("SIGN-Z03") else "")}
{feature(ctx, "KA-02", ("The heart", "Das Herz"), ("Market square and fountain", "Marktplatz und Brunnen"), [
    ("Red sandstone slabs around a nine-metre fountain, where a bronze Forest Warden "
     "stands with his hand on a red stag above four bronze stag-head spouts. Six market stalls, a great old linden with the bounty "
     "board, and the town hall on the north side.",
     "Rote Sandsteinplatten um einen neun Meter breiten Brunnen, wo ein bronzener Forstwart "
     "mit der Hand auf einem Rothirsch über vier bronzenen Hirschkopf-Speiern steht. Sechs Marktstände, eine große alte Linde mit "
     "dem Kopfgeldbrett und im Norden das Rathaus.")], flip=True)}
{feature(ctx, "VW-02", ("Captain Roland's post", "Hauptmann Rolands Posten"), ("Town Hall and Watch House", "Rathaus und Wachhaus"), [
    ("The grandest building in town: an arcade of four sandstone arches below, two richly carved half-timbered floors "
     "above, corner oriels and a slate bell turret. The guard room is at the back.",
     "Das prächtigste Gebäude der Stadt: unten eine Arkade aus vier Sandsteinbögen, darüber zwei reich geschnitzte Fachwerkgeschosse, "
     "Ecktürmchen und ein schiefergedecktes Glockentürmchen. Die Wachstube liegt dahinter.")])}
{feature(ctx, "KA-08", ("After dark", "Nach Einbruch der Dunkelheit"), ("Elmara at night", "Elmara bei Nacht"), [
    ("Lanterns on wet cobbles, candlelight in small leaded windows, the inn spilling light onto the square, and the top of "
     "Elwyn's tower glowing faintly red above the roofs. Every hour the night watchman sings. It is the oldest song in town, every child "
     "falls asleep to it, and nobody knows who made it.",
     "Laternen auf nassem Pflaster, Kerzenlicht in kleinen Butzenscheiben, das Gasthaus, das Licht auf den Platz wirft, und die "
     "Spitze von Elwyns Turm, die schwach rot über den Dächern glüht. Zu jeder Stunde singt der Nachtwächter. Es ist das älteste Lied der "
     "Stadt, jedes Kind schläft damit ein, und niemand weiß, von wem es ist.")], flip=True)}
{if_pic(ctx, "IT-12", ("A quiet minute", "Eine ruhige Minute"), ("The chapel of the Sun", "Die Kapelle der Sonne"), [
    ("A golden sun hangs over the altar, and the windows put coloured light on the floor. In a niche at the side stands Ismere the "
     "Lampbearer, carved in wood, with her lantern raised.",
     "Über dem Altar hängt eine goldene Sonne, und die Fenster werfen buntes Licht auf den Boden. In einer Nische an der Seite steht Ismere "
     "die Lampenträgerin, aus Holz geschnitzt, mit erhobener Laterne."),
    ("When somebody in town has died, Keeper Ambrose lights a lamp and has a word with her. “Ismere, here is Dorothea's husband. He is slow on "
     "stairs. Wait for him.”",
     "Wenn in der Stadt jemand gestorben ist, zündet Lampenhüter Ambrose eine Lampe an und redet kurz mit ihr. „Ismere, hier kommt Dorotheas "
     "Mann. Er ist langsam auf Treppen. Warte auf ihn.“")])}
<h2 style="margin-top:72px">{t("Places in town", "Orte in der Stadt")}</h2>
{table(ctx, [("Place", "Ort"), ("Who", "Wer"), ("Why you go there", "Warum du hingehst")], [
    [("Rune Portal", "Runenportal"), ("Travellers from other cities", "Reisende aus anderen Städten"), ("Return point, when it is not dark", "Rückkehrpunkt, wenn es nicht gerade dunkel ist")],
    [("Town Hall & Watch House", "Rathaus & Wachhaus"), ("Captain Roland", "Hauptmann Roland"), ("The main quests", "Die Hauptquests")],
    [("Forge", "Schmiede"), "Harlan", ("Weapons, armour, pelts, forging", "Waffen, Rüstung, Felle, Schmieden")],
    [("Barracks & Training Yard", "Kaserne & Übungsplatz"), "Bron", ("Paladin guild", "Paladin-Gilde")],
    [("Hunters' Lodge", "Jägerhütte"), "Calder", ("Ranger guild and archery range", "Ranger-Gilde und Bogenschießplatz")],
    [("Herbalist's House & Spring Shrine", "Kräuterhaus & Quellschrein"), "Mira", ("White Mage guild, herbs, alchemy", "Weißmagier-Gilde, Kräuter, Alchemie")],
    [("Elwyn's Tower", "Elwyns Turm"), "Elwyn", ("Elementalist guild and rune circle", "Elementaristen-Gilde und Runenkreis")],
    [("Inn: the Wolf's Rest", "Gasthaus: Zur Wolfsrast"), ("The innkeeper", "Der Wirt"), ("Return point, food", "Rückkehrpunkt, Essen")],
    [("General store", "Krämerladen"), ("The storekeeper", "Der Krämer"), ("Potions, supplies, bags", "Tränke, Vorräte, Taschen")],
    [("Chapel of the Sun", "Kapelle der Sonne"), ("Keeper Ambrose", "Lampenhüter Ambrose"), ("The shelves of lamps and names", "Die Regale mit Lampen und Namen")],
    [("North Gate & Watchtower", "Nordtor & Wachturm"), ("The guards", "Die Wachen"), ("The road to Illyron and the way into the Wolfwood", "Die Straße nach Illyron und der Weg in den Wolfwood")],
])}
<h2 style="margin-top:72px">{t("Around the wall", "Rund um die Mauer")}</h2>
{ctx.gallery([
    ("KA-09", t("Misty dawn at the mill pond", "Nebliger Morgen am Mühlteich")),
    ("VW-09", t("The farmstead and fields", "Der Bauernhof und die Felder")),
    ("VW-03", t("Through the west postern", "Durch die Westpforte")),
    *([("PLACE-L04", t("The camp of the border villages, below the closed gate", "Das Lager der Grenzdörfer vor dem geschlossenen Tor"))] if ctx.has("PLACE-L04") else []),
], "gallery-2" if ctx.has("PLACE-L04") else "gallery-3")}""")


ZONES = [
    ("F1", ("Forest edge & meadow", "Waldrand & Wiese"), ("0–100 m", "0–100 m"),
     ("Birch, hazel, brambles and tall grass. Herbs to gather, deer and rabbits.", "Birken, Haseln, Brombeeren und hohes Gras. Kräuter zum Sammeln, Rehe und Hasen.")),
    ("F2", ("Woodcutters' fringe", "Holzfällersaum"), ("100–250 m", "100–250 m"),
     ("Stumps, log piles and a woodcutter's shelter. The first wolves.", "Baumstümpfe, Holzstapel und ein Holzfällerunterstand. Die ersten Wölfe.")),
    ("F3", ("Beech-oak forest", "Buchen-Eichen-Wald"), ("250–500 m", "250–500 m"),
     ("Silver beech trunks like pillars, old oaks, light shafts. Wolf packs and boar.", "Silberne Buchenstämme wie Säulen, alte Eichen, Lichtstrahlen. Wolfsrudel und Wildschweine.")),
    ("F4", ("Stream gorge", "Bachschlucht"), ("Crossing F3", "Quer durch F3"),
     ("A rocky stream, a small waterfall and a fallen-tree bridge.", "Ein felsiger Bach, ein kleiner Wasserfall und eine Brücke aus einem umgestürzten Baum.")),
    ("F5", ("The old glade", "Die alte Lichtung"), ("~400 m north", "~400 m nördlich"),
     ("A ring of standing stones, an ancient oak, glowing motes at night.", "Ein Ring stehender Steine, eine uralte Eiche, leuchtende Funken in der Nacht.")),
    ("F6", ("Spruce-fir deep wood", "Fichten-Tannen-Tiefwald"), ("500–900 m", "500–900 m"),
     ("Dark spruce, needle floor, deadfall and little light. Dark wolves.", "Dunkle Fichten, Nadelboden, Totholz und wenig Licht. Dunkle Wölfe.")),
    ("F7", ("The wolf den", "Der Wolfsbau"), ("~700 m", "~700 m"),
     ("A rock outcrop with a cave mouth, bones and gnawed antlers. The Alpha.", "Ein Felsvorsprung mit Höhleneingang, Knochen und abgenagten Geweihen. Der Alpha.")),
    ("F8", ("Ruined watchtower", "Verfallener Wachturm"), ("~600 m north-west", "~600 m nordwestlich"),
     ("A collapsed stone tower, overgrown. A view, and a lost satchel.", "Ein eingestürzter, überwucherter Steinturm. Eine Aussicht und eine verlorene Tasche.")),
    ("F9", ("Hunter's blind & camp", "Hochsitz & Lager"), ("~350 m", "~350 m"),
     ("A raised hunting stand, an abandoned campfire, a lean-to.", "Ein Hochsitz, ein verlassenes Lagerfeuer, ein Unterstand.")),
]


def wolfwood(ctx):
    t = ctx.t
    rows = [[z, n, d, w] for z, n, d, w in ZONES]
    return section(f"""
{feature(ctx, "KA-06", ("The forest", "Der Wald"), ("Rings that grow darker", "Ringe, die dunkler werden"), [
    ("About a square kilometre of old forest north and west of the town, laid out in rings. Near the "
     "wall it is sunny and safe; further in, the trees get older and taller and the wolves get bolder.",
     "Etwa ein Quadratkilometer alter Wald nördlich und westlich der Stadt, in Ringen angelegt. Nahe der Mauer "
     "ist es sonnig und sicher; weiter drinnen werden die Bäume älter und höher und die Wölfe kühner.")])}
{feature(ctx, "TD-04", ("The map", "Die Karte"), ("Ten zones", "Zehn Zonen"), [
    ("Each zone has its own trees, its own light and its own job in the journey, so you always have a feeling for how deep "
     "you are.",
     "Jede Zone hat ihre eigenen Bäume, ihr eigenes Licht und ihre eigene Rolle auf der Reise, sodass du immer ein Gefühl dafür "
     "hast, wie tief du drin bist.")], flip=True)}
<h2 style="margin-top:72px">{t("Zone by zone", "Zone für Zone")}</h2>
{table(ctx, [("Zone", "Zone"), ("Name", "Name"), ("From the town", "Von der Stadt aus"), ("What is there", "Was dort ist")], rows)}
<h2 style="margin-top:72px">{t("Pictures from the forest", "Bilder aus dem Wald")}</h2>
{ctx.gallery([
    ("KA-05", t("Wolves at the forest edge, at dusk", "Wölfe am Waldrand in der Dämmerung")),
    (("WOOD-CLEARING", "KA-07"), t("The woodcutters' clearing", "Die Lichtung der Holzfäller") if ctx.has("WOOD-CLEARING") else t("The wolf den", "Der Wolfsbau")),
    ("BE-02", t("From the north-west, over the forest to the town", "Von Nordwesten über den Wald zur Stadt")),
    ("VW-10", t("From the forest ridge", "Vom Waldkamm aus")),
    ("SD-02", t("Calder's hunting stand in the beech forest", "Calders Hochsitz im Buchenwald")),
    ("LIFE-SPIRITS", t("Moss folk at the spring, and Saelin drawing them", "Moosvolk an der Quelle, und Saelin zeichnet es")),
    ("LIFE-CLAWS", t("Higher than a bear can reach", "Höher, als ein Bär reichen kann")),
    ("LIFE-POACHER", t("Runa heard you a while ago", "Runa hat dich schon längst gehört")),
    ("LIFE-CHARCOAL", t("The charcoal burner shares his supper", "Der Köhler teilt sein Abendbrot")),
    ("LIFE-CAMP", t("Nobody wants to go home yet", "Noch will keiner nach Hause")),
    ("CO-03", t("A campfire at the hunters' camp, at dusk", "Ein Lagerfeuer im Jägerlager, in der Dämmerung")),
], "gallery-3 gallery-169")}""")


def road(ctx):
    t = ctx.t
    steps = [
        (("North Gate", "Nordtor"), ("The big gate toward Illyron. The merchant's cart waits here.", "Das große Tor Richtung Illyron. Hier wartet der Händlerkarren.")),
        (("Milestone and wayside shrine", "Meilenstein und Wegschrein"), ("Gravel, two worn tracks with grass between them, tall beeches on either side.", "Kies, zwei ausgefahrene Spuren mit Gras dazwischen, hohe Buchen zu beiden Seiten.")),
        (("The stone bridge", "Die Steinbrücke"), ("A small arch over a brook.", "Ein kleiner Bogen über einen Bach.")),
        (("The ambush point", "Der Hinterhalt"), ("An overturned cart and scattered crates. Two waves to survive.", "Ein umgestürzter Karren und verstreute Kisten. Zwei Wellen zu überleben.")),
        (("The wounded scout", "Der verwundete Kundschafter"), ("He has seen what walks on the hill. His advice: do not stop there.", "Er hat gesehen, was auf dem Hügel umgeht. Sein Rat: Haltet dort nicht an.")),
        (("The dungeon entrance", "Der Verlieseingang"), ("An overgrown stone archway into a hillside, carved with wolf heads.", "Ein überwucherter Steinbogen in einen Hang, mit eingemeißelten Wolfsköpfen.")),
        (("The Southbank Watchtower", "Der Wachturm am Südufer"), ("The end of the vertical slice, with Illyron below.", "Das Ende der Vertical Slice, mit Illyron darunter.")),
    ]
    return section(f"""
{feature(ctx, "VW-08", ("Leaving Elmara", "Elmara verlassen"), ("A cart, a merchant and a black scale", "Ein Karren, ein Händler und eine schwarze Schuppe"), [
    ("Once the Alpha is dead, Captain Roland sends a cart to Illyron. It takes a black scale from the forest to people who may know what it "
     "is, and it is to bring back new amber for the lamps. Joren guards it, Liora will choose the amber, and you walk beside them.",
     "Sobald der Alpha tot ist, schickt Hauptmann Roland einen Karren nach Illyron. Er bringt eine schwarze Schuppe aus dem Wald zu Leuten, "
     "die vielleicht wissen, was sie ist, und soll neuen Bernstein für die Lampen zurückbringen. Joren bewacht ihn, Liora sucht den "
     "Bernstein aus, und du gehst neben ihnen her."),
    ("The merchant, Jasper Stroll, is afraid of everything and drives on anyway. The road is quiet for a while.",
     "Der Händler, Jasper Stroll, hat vor allem Angst und fährt trotzdem weiter. Eine Weile lang ist die Straße ruhig.")])}
<h2 style="margin-top:56px">{t("Along the road", "Entlang der Straße")}</h2>
<ol class="loops loops-3">{"".join(f'<li><span class="loop-label">{ctx.t(*a)}</span><p>{ctx.t(*b)}</p></li>' for a, b in steps)}</ol>
<div style="margin-top:56px">{ctx.gallery([
    ("RD-02", t("The ambush: two waves of bandits at the overturned cart", "Der Hinterhalt: zwei Wellen von Banditen am umgestürzten Karren")),
    ("RD-04", t("The wounded scout points to the arch on the hill", "Der verwundete Kundschafter zeigt auf den Bogen am Hügel")),
], "gallery-2 gallery-169")}</div>
<div style="margin-top:80px">
{feature(ctx, "DG-01", ("Beneath the hill", "Unter dem Hügel"), ("The Wolf's Barrow", "Das Wolfsgrab"), [
    ("Four stretches of halls, a bridge over a chasm, three mini bosses, a round boss chamber, and a tunnel back out to "
     "the road. Best with other players.",
     "Vier Abschnitte voller Hallen, eine Brücke über einen Abgrund, drei Zwischenbosse, eine runde Bosskammer und ein Tunnel zurück "
     "zur Straße. Am besten mit anderen Spielern."),
    ("It is the tomb of Ulfar, who carried a shield beside a hero 1,700 years ago. His lamps should have gone out long ago.",
     "Es ist das Grab von Ulfar, der vor 1.700 Jahren neben einem Helden den Schild trug. Seine Lampen hätten längst ausgehen müssen.")],
    extra=f'<p><a class="text-link" href="{ctx.url("world/barrow.html")}">{t("Go into the barrow", "Ins Hügelgrab gehen")}</a></p>',
    flip=True)}
</div>
{road_end(ctx)}""")


def road_end(ctx):
    pics = shots(ctx, [
        ("STORY-S16", ("From the Southbank Watchtower you see the bridge, the river and the whole city", "Vom Wachturm am Südufer siehst du die Brücke, den Fluss und die ganze Stadt")),
        ("PLACE-L05", ("The Temple of Arcadhos, the highest roof in Illyron", "Der Tempel des Arcadhos, das höchste Dach von Illyron")),
    ], style="margin-top:28px")
    return f'<h2 style="margin-top:72px">{ctx.t("Where the road ends", "Wo die Straße endet")}</h2>{pics}' if pics else ""


def barrow_pics(ctx, *items):
    return shots(ctx, [*items], style="margin:-32px 0 88px")


def barrow_page(ctx):
    """The dungeon, in the order you walk it. Mini bosses: _Docs/Story/Compiled/25_Characters.md, Part B; rooms: _Docs/15 (29 Dec 2026)."""
    t = ctx.t
    when = ("About 270 years ago", "Vor etwa 270 Jahren")
    return section(f"""
<div class="intro" style="margin-bottom:80px">
  <div class="prose">
    <p class="big">{t("After dark the merchant's cart cannot get past the hill, and it cannot go back. Between the stones pale figures are coming down, slowly, one behind another, as if to church.",
                      "Nach Einbruch der Dunkelheit kommt der Händlerkarren nicht am Hügel vorbei, und zurück kann er auch nicht. Zwischen den Steinen kommen blasse Gestalten herunter, langsam, eine hinter der anderen, wie auf dem Weg zur Kirche.")}</p>
    <p>{t("It is the tomb of Ulfar, who carried a shield beside the hero Arcadhos 1,700 years ago. The halls are far too high for humans, because "
          "they were built for somebody who could fly. The people he had helped to free swore to keep his lamps burning and called themselves the "
          "Wolf Vigil. Today nobody remembers them, but their dead still stand guard.",
          "Es ist das Grab von Ulfar, der vor 1.700 Jahren neben dem Helden Arcadhos den Schild trug. Die Hallen sind viel zu hoch für Menschen, "
          "denn sie wurden für jemanden gebaut, der fliegen konnte. Die Leute, die er mit befreit hatte, schworen, seine Lampen am Brennen zu "
          "halten, und nannten sich die Wolfswacht. Heute erinnert sich niemand mehr an sie, aber ihre Toten halten noch immer Wache.")}</p>
  </div>
  {facts(ctx, [
      (("Where", "Wo"), ("Under a hill on the road to Illyron", "Unter einem Hügel an der Straße nach Illyron")),
      (("Players", "Spieler"), ("1 to 4; companions fill the empty places", "1 bis 4, Gefährten füllen freie Plätze")),
      (("Level", "Stufe"), ("8 to 10", "8 bis 10")),
      (("Bosses", "Bosse"), ("Three mini bosses and the Barrow Warden", "Drei Zwischenbosse und der Hügelgrabwächter")),
      (("Time", "Dauer"), ("About 35 minutes the first time", "Etwa 35 Minuten beim ersten Mal")),
  ])}
</div>
<h2 style="margin-bottom:28px">{t("The horn, the hundred and the names", "Das Horn, die Hundert und die Namen")}</h2>
{feature(ctx, "STORY-HORN" if ctx.has("STORY-HORN") else "STORY-LAMPS", when, ("The night of the horn", "Die Nacht des Horns"), [
    ("One night a hired company came up the hill road. They wanted the amber in hundreds of lamps. The huntsman of the Wolf Vigil blew his "
     "horn, and a hundred people from Elmara and the farms came running. The company did not get in. None of the hundred went home.",
     "Eines Nachts kam eine angeheuerte Kompanie die Hügelstraße herauf. Sie wollte den Bernstein aus Hunderten von Lampen. Der Jäger der "
     "Wolfswacht blies sein Horn, und hundert Menschen aus Elmara und von den Höfen kamen gerannt. Die Kompanie kam nicht hinein. Von den "
     "hundert ging keiner nach Hause.")])}
{feature(ctx, "STORY-LAMPS", ("The winter after it", "Der Winter danach"), ("One keeper left", "Eine Hüterin bleibt"), [
    ("One keeper was left. She carved every name into the wall and kept the lamps burning alone for one winter. Then the oil ran out, and "
     "that was the end of the Vigil. All of them still do their duty, and all of them do it wrong.",
     "Eine Hüterin blieb übrig. Sie ritzte jeden Namen in die Wand und hielt die Lampen einen Winter lang allein am Brennen. Dann ging das "
     "Öl aus, und das war das Ende der Wolfswacht. Sie alle tun noch immer ihre Pflicht, und sie alle tun sie falsch.")], flip=True)}

<h2 style="margin-top:72px;margin-bottom:28px">{t("The way down", "Der Weg hinunter")}</h2>
{feature(ctx, "DG-GERWIN", ("The upper barrow", "Das obere Grab"), ("Garrick the Huntsman", "Garrick der Jäger"), [
    ("The door is wide enough to ride a house through. Behind it the dead climb out of the walls, slowly at first.",
     "Durch die Tür könnte man ein ganzes Haus reiten. Dahinter steigen die Toten aus den Wänden, langsam zuerst."),
    ("Garrick blew his horn that night until it broke. Now he lies by the door with his hounds Griff, Hask and old True in the arches "
     "around him, and guards the way in. He does not know that what he fears is already inside.",
     "In jener Nacht blies Garrick sein Horn, bis es zerbrach. Jetzt liegt er an der Tür, in den Bögen um ihn herum seine Hunde Griff, "
     "Hask und der alte True, und bewacht den Eingang. Er weiß nicht, dass das, wovor er sich fürchtet, längst drinnen ist.")])}
{barrow_pics(ctx, ("DG-02", ("The first pack, in the entrance hall", "Das erste Rudel in der Eingangshalle")),
             ("TOMB-KENNEL", ("He lets the hounds loose", "Er lässt die Hunde los")))}
{feature(ctx, "DG-COLOSSUS", ("The chasm", "Der Abgrund"), ("The Bone Colossus", "Der Knochenkoloss"), [
    ("Stairs lead down to a chasm where dead lamps hang on long chains, and a bridge without a railing leads across it.",
     "Eine Treppe führt hinunter zu einem Abgrund, in dem erloschene Lampen an langen Ketten hängen, und eine Brücke ohne Geländer führt hinüber."),
    ("A hundred people answered a horn one night, and none of them went home. Their bones were laid in one place, because no one "
     "could tell them apart. Something in the dark has picked them all up at once.",
     "Hundert Menschen folgten eines Nachts einem Horn, und keiner von ihnen kam nach Hause. Ihre Gebeine wurden an einem Ort "
     "bestattet, weil niemand sie mehr auseinanderhalten konnte. Etwas im Dunkeln hat sie alle auf einmal aufgehoben.")], flip=True)}
{barrow_pics(ctx, ("TOMB-LEDGE", ("The ledge path, and a chain at the right moment", "Der Pfad am Abgrund, und eine Kette im richtigen Moment")),
             ("DG-03", ("The bridge: skeleton archers and a bone wolf over the chasm", "Die Brücke: Skelettbogenschützen und ein Knochenwolf über dem Abgrund")))}
{feature(ctx, "DG-MARGARETHE", ("The vigil halls", "Die Hallen der Wolfswacht"), ("Margery Venn, the Last Keeper", "Margery Venn, die letzte Hüterin"), [
    ("Here the keepers lived, in small cells beside the long hall of lamps. Their oath still stands on the oldest wall.",
     "Hier lebten die Hüter, in kleinen Kammern neben der langen Lampenhalle. An der ältesten Wand steht noch ihr Schwur."),
    ("Margery's is the last name on the altar. She was a weaver from Elmara, and she knew every name on the walls by heart. "
     "Once she kept the lamps. Now she puts them out, one after another.",
     "Margerys Name ist der letzte auf dem Altar. Sie war eine Weberin aus Elmara und kannte jeden Namen an den Wänden auswendig. "
     "Einst hütete sie die Lampen. Jetzt löscht sie sie, eine nach der anderen.")])}
{barrow_pics(ctx, ("TOMB-LAMPS", ("The lamp hall, and what drifts between the lamps", "Die Lampenhalle, und was zwischen den Lampen schwebt")),
             ("DG-07", ("The Wolf Vigil's altar, and a sealed door that starts to open", "Der Altar der Wolfswacht und eine versiegelte Tür, die sich öffnet")))}
{feature(ctx, "DG-04", ("The last chamber", "Die letzte Kammer"), ("The Barrow Warden", "Der Hügelgrabwächter"), [
    ("Behind the sealed door waits an old guardian's body, and something else that wears it. Step out of the line of its blow. Halfway through the fight the "
     "armour cracks, and what is inside breaks free.",
     "Hinter der versiegelten Tür wartet der Körper eines alten Wächters und etwas anderes, das ihn trägt. Geh aus der Bahn seines Hiebs. Mitten im "
     "Kampf bricht die Rüstung auf, und was in ihr steckt, kommt frei."),
    ("One lamp after another goes out while you fight. Stay near the ones that still burn.",
     "Während ihr kämpft, geht eine Lampe nach der anderen aus. Bleibt bei denen, die noch brennen.")], flip=True)}
{barrow_pics(ctx, ("DG-05", ("Phase two: the wolf spirit breaks free", "Phase zwei: Der Wolfsgeist bricht hervor")),
             ("DG-06", ("Back into the light, out through the tunnel to the road", "Zurück ins Licht, durch den Tunnel hinaus zur Straße")))}
""")


def two_winters(ctx):
    amber = [
    ("Cracks run through the gold, and somebody catches you. “Good. You're breathing. That's the hard part, the rest is walking.” Lyvara is "
     "a priestess and healer of the Temple of Arcadhos. She talks a lot, and she needs some time before she tells you: four winters have "
     "passed, and you have not aged a day.",
     "Risse laufen durch das Gold, und jemand fängt dich auf. „Gut. Du atmest. Das war der schwere Teil, der Rest ist Laufen.“ Lyvara ist "
     "Priesterin und Heilerin des Tempels des Arcadhos. Sie redet viel, und sie braucht eine Weile, bis sie es dir sagt: Vier Winter sind "
     "vergangen, und du bist keinen Tag älter geworden.")]
    city = [
    ("Joren and Liora are gone. Nobody knows where. At the Southbank Watchtower the guard has never heard your name. Below lies Illyron, "
     "full of refugees, and above it flickers the ring of the small moon.",
     "Joren und Liora sind fort. Niemand weiß, wohin. Am Wachturm am Südufer hat der Wachposten deinen Namen noch nie gehört. Unten liegt "
     "Illyron voller Flüchtlinge, und darüber flackert der Ring des kleinen Mondes.")]
    if ctx.has("STORY-S15"):
        return (feature(ctx, "STORY-S15", ("1773", "1773"), ("Four winters", "Vier Winter"), amber)
                + feature(ctx, ("STORY-S16", "OH-GATE"), ("The last hill", "Der letzte Hügel"), ("Illyron below, the ring above", "Unten Illyron, oben der Ring"), city, flip=True))
    return feature(ctx, "OH-GATE", ("1773", "1773"), ("Four winters", "Vier Winter"), amber + city)


def story(ctx):
    t = ctx.t
    slice_shots = [
        ("STORY-02", ("On the road to Illyron, the cart is ambushed", "Auf der Straße nach Illyron wird der Karren überfallen")),
        ("RD-04", ("The wounded scout, and his warning about the hill", "Der verwundete Kundschafter und seine Warnung vor dem Hügel")),
        ("DG-07", ("The altar of the Wolf Vigil, who once kept the lamps", "Der Altar der Wolfswacht, die einst die Lampen hütete")),
        ("DG-05", ("The Barrow Warden, who is not who he looks like", "Der Hügelgrabwächter, der nicht der ist, nach dem er aussieht")),
    ]
    return section(f"""
<div class="intro" style="margin-bottom:80px">
  <div class="prose">
    <p class="big">{t("On the last warm day of 1765, three children find a piece of raw amber in a brook. All three touch it, and it lights "
                      "up gold, blue and red. That night their village burns.",
                      "Am letzten warmen Tag des Jahres 1765 finden drei Kinder in einem Bach ein Stück rohen Bernstein. Alle drei fassen es "
                      "an, und es leuchtet auf: golden, blau und rot. In dieser Nacht brennt ihr Dorf.")}</p>
    <p>{t("Joren and his sister Liora flee with their father to the border town of Elmara. The third child is sent far away, with no proper "
          "goodbye. Only the grandfather knows why. The third child is you, and four years later you come home.",
          "Joren und seine Schwester Liora fliehen mit ihrem Vater in die Grenzstadt Elmara. Das dritte Kind wird weit fortgeschickt, ohne "
          "richtigen Abschied. Nur der Großvater weiß, warum. Das dritte Kind bist du, und vier Jahre später kommst du nach Hause.")}</p>
    <p>{t("This page tells the story of the vertical slice to its end. If you would rather play it first, stop here.",
          "Diese Seite erzählt die Geschichte der Vertical Slice bis zum Schluss. Wenn du sie lieber zuerst spielen willst, hör hier auf.")}</p>
  </div>
  {facts(ctx, [
      (("The year", "Das Jahr"), ("1769, four years after the fire", "1769, vier Jahre nach dem Brand")),
      (("The kingdom", "Das Königreich"), ("Arcadhia, thirty years into a border war", "Arcadhia, seit dreißig Jahren im Grenzkrieg")),
      (("You", "Du"), ("Almost eighteen, and set on becoming an adventurer", "Fast achtzehn und fest entschlossen, Abenteurer zu werden")),
      (("Your friends", "Deine Freunde"), ("Joren and Liora, brother and sister", "Joren und Liora, Bruder und Schwester")),
      (("In the sky", "Am Himmel"), ("Two moons, and a silver ring that has begun to flicker", "Zwei Monde und ein silberner Ring, der zu flackern beginnt")),
  ])}
</div>

{if_pic(ctx, "PLACE-L03", ("1765", "1765"), ("Oldmere", "Oldmere"), [
    ("Fifteen low timber houses, a wooden bridge and a mill wheel, eight days east of Elmara. A village too small for any tax list. "
     "Everybody knew everybody, and there was nothing to steal.",
     "Fünfzehn niedrige Holzhäuser, eine Holzbrücke und ein Mühlrad, acht Tage östlich von Elmara. Ein Dorf, zu klein für jede Steuerliste. "
     "Jeder kannte jeden, und zu stehlen gab es nichts."),
    ("The three of you still see it the way it was on that last warm day.",
     "Ihr drei seht es noch immer so vor euch, wie es an diesem letzten warmen Tag war.")], flip=True)}

{feature(ctx, "LIFE-STORY", ("Long ago", "Vor langer Zeit"), ("The way they tell it in Elmara", "Wie man es in Elmara erzählt"), [
    ("Once the whole land belonged to the Aldhar, who had wings. They built towers without stairs, and they fetched slaves from other "
     "worlds to carry the stones. Then the Silver Clans wanted to let the slaves go, and the Black Clans did not. They fought about it for "
     "more than a hundred years, until the hero Arcadhos ended it.",
     "Einst gehörte das ganze Land den Aldhar, und die hatten Flügel. Sie bauten Türme ohne Treppen, und zum Steineschleppen holten sie "
     "Sklaven aus anderen Welten. Dann wollten die Silbernen Clans die Sklaven freilassen und die Schwarzen Clans nicht. Darüber "
     "kämpften sie mehr als hundert Jahre, bis der Held Arcadhos dem ein Ende machte."),
    ("The losers were shut into the small moon, with a silver ring around it so that they would stay there. The winners flew away. Those "
     "they had freed kept the land, the ruins and the songs, and here and there a hill with a hero under it and a promise to keep his lamps "
     "burning. That was about 1,700 years ago. Most people believe half of it.",
     "Die Verlierer wurden in den kleinen Mond gesperrt, mit einem silbernen Ring darum, damit sie dort bleiben. Die Sieger flogen fort. "
     "Den Befreiten blieben das Land, die Ruinen und die Lieder, und hier und da ein Hügel mit einem Helden darunter und dem Versprechen, "
     "seine Lampen am Brennen zu halten. Das ist etwa 1.700 Jahre her. Die meisten glauben die Hälfte davon.")])}

{feature(ctx, ("STORY-S02", "VL-02"), ("Elmara, 1769", "Elmara, 1769"), ("One gate, one night", "Ein Tor, eine Nacht"), [
    ("You walk into Elmara with everything you own on your back, and your friends left yesterday. They are out with the lamp cart, twelve "
     "days on the road. “You've waited four years,” says the smith, their father. “You'll live.” So you join one of the four guilds, take "
     "small jobs and learn the names of a whole town.",
     "Du kommst mit allem, was du besitzt, auf dem Rücken nach Elmara, und deine Freunde sind gestern aufgebrochen. Sie sind mit dem "
     "Lampenkarren unterwegs, zwölf Tage lang. „Du hast vier Jahre gewartet“, sagt der Schmied, ihr Vater. „Du wirst es überleben.“ Also "
     "trittst du einer der vier Gilden bei, übernimmst kleine Aufträge und lernst die Namen einer ganzen Stadt."),
    ("Then a cart rolls up with five children on it and no driver. Behind it come two hundred people from the border villages. The gate stays "
     "shut while four guild masters argue. You are too new to have quarrelled with anybody, so you carry the messages. Each guild knows one "
     "thing that makes no sense alone. On one table, together, it does. The gate opens, and that night four guilds stand on one wall.",
     "Dann rollt ein Karren heran, mit fünf Kindern darauf und ohne Kutscher. Dahinter kommen zweihundert Menschen aus den Grenzdörfern. "
     "Das Tor bleibt zu, während vier Gildenmeister streiten. Du bist zu neu, um dich schon mit jemandem zerstritten zu haben, also trägst "
     "du die Nachrichten. Jede Gilde weiß eine Sache, die allein keinen Sinn ergibt. Zusammen, auf einem Tisch, ergibt sie einen. Das Tor "
     "geht auf, und in dieser Nacht stehen vier Gilden auf einer Mauer.")], flip=True)}
{shots(ctx, [
    ("STORY-S03", ("Five children, one horse, and nobody holding the reins", "Fünf Kinder, ein Pferd, und niemand hält die Zügel")),
    ("PLACE-L04", ("The camp on the meadow, below the closed gate", "Das Lager auf der Wiese, vor dem geschlossenen Tor")),
    *pair(ctx, ("STORY-S04", ("Four answers at a closed gate", "Vier Antworten an einem geschlossenen Tor")),
          ("STORY-S05", ("Four pieces, one picture", "Vier Teile, ein Bild"))),
    ("STORY-S06", ("The gate opens", "Das Tor geht auf")),
    ("STORY-S07", ("Four guilds on one wall", "Vier Gilden auf einer Mauer")),
])}

{feature(ctx, ("STORY-S09", "IT-05"), ("Three again", "Wieder zu dritt"), ("The lamp cart and the supper", "Der Lampenkarren und das Abendessen"), [
    ("The cart comes home full of dead lamps. Joren stops in the middle of a joke. Liora drops the lamp in her hands. For a few days "
     "everything is as it was at the brook. When somebody steals the light from the town wall, the three of you chase the thief over the "
     "roofs, and it turns out to be somebody the whole town loves.",
     "Der Karren kommt voller toter Lampen zurück. Joren bricht mitten in einem Witz ab. Liora lässt die Lampe fallen, die sie gerade hält. "
     "Ein paar Tage lang ist alles wie damals am Bach. Als jemand das Licht von der Stadtmauer stiehlt, jagt ihr den Dieb zu dritt über "
     "die Dächer, und es ist jemand, den die ganze Stadt liebt."),
    ("You turn eighteen at your grandfather's table. He looks at the three of you together and drops a cup. He won't say why. At midnight "
     "Liora gives you a present on a cord. It is the amber from the brook.",
     "Achtzehn wirst du am Tisch deines Großvaters. Er sieht euch drei zusammen an und lässt eine Tasse fallen. Warum, sagt er nicht. Um "
     "Mitternacht gibt dir Liora ein Geschenk an einer Schnur. Es ist der Bernstein aus dem Bach.")])}
{shots(ctx, [
    ("STORY-S10", ("Keep the lamp: everybody in town gives the amber they can spare", "Hüte die Lampe: Alle in der Stadt geben, was sie an Bernstein entbehren können")),
    ("STORY-S11", ("The supper, and the cup your grandfather drops", "Das Abendessen, und die Tasse, die dein Großvater fallen lässt")),
    *pair(ctx, ("STORY-S17", ("The three of you on the wall at night", "Ihr drei nachts auf der Mauer")),
          ("STORY-S18", ("The last evening at the inn", "Der letzte Abend im Gasthaus"))),
    *pair(ctx, ("STORY-S08", ("The morning after, and what the night watchman finds", "Der Morgen danach, und was der Nachtwächter findet")),
          ("STORY-S12", ("The promise at the burned trees", "Das Versprechen bei den verbrannten Bäumen"))),
])}

{feature(ctx, "ACT-DRAGON-SAWMILL", ("The North Gate", "Das Nordtor"), ("The night nobody sleeps", "Die Nacht, in der niemand schläft"), [
    ("Wolves come out of the Wolfwood. They are singed, and they are not hunting, they are running. Deep in the forest the trees are burned "
     "in a way Joren knows, and under them lies a black scale as big as your palm. The three of you promise each other to find out who "
     "burned your home.",
     "Aus dem Wolfwood kommen Wölfe. Ihr Fell ist versengt, und sie jagen nicht, sie fliehen. Tief im Wald sind Bäume auf eine Art "
     "verbrannt, die Joren kennt, und darunter liegt eine schwarze Schuppe, so groß wie deine Handfläche. Ihr drei versprecht euch "
     "herauszufinden, wer euer Zuhause verbrannt hat."),
    ("What burned your home is still in the wood, and it is hungry. At Oldmere everybody was asleep, says Joren, so this time nobody will be. "
     "The council has no better plan, until old Grandmother Adelaide asks for a piece of chalk and draws a children's game on the captain's "
     "map. The dragon counts to nine, and by nine you had better be standing in the light of a lamp.",
     "Was euer Zuhause verbrannt hat, ist noch im Wald, und es hat Hunger. In Oldmere haben alle geschlafen, sagt Joren, also schläft diesmal "
     "niemand. Der Rat hat keinen besseren Plan, bis die alte Großmutter Adelaide um ein Stück Kreide bittet und ein Kinderspiel auf die Karte "
     "des Hauptmanns malt. Der Drache zählt bis neun, und bei neun stehst du besser im Licht einer Lampe."),
    ("The next evening four lamps hang on poles in the field before the North Gate, and there is a candle in every window. The old watchman "
     "blows three long notes on his horn. You stand out there with your friends, and over the wood the stars go out, one row after another. "
     "Behind you, on the wall, the whole town begins to count.",
     "Am nächsten Abend hängen vier Lampen an Pfählen auf dem Feld vor dem Nordtor, und in jedem Fenster brennt eine Kerze. Der alte "
     "Nachtwächter bläst drei lange Töne auf seinem Horn. Du stehst mit deinen Freunden da draußen, und über dem Wald gehen die Sterne aus, "
     "eine Reihe nach der anderen. Hinter dir, auf der Mauer, beginnt die ganze Stadt zu zählen.")], flip=True)}
{shots(ctx, pair(ctx, ("ACT-DRAGON-LAMPS", ("Four lamps on the field before the North Gate, and a whole town awake behind the wall", "Vier Lampen auf dem Feld vor dem Nordtor, und hinter der Mauer ist die ganze Stadt wach")),
          ("ACT-DRAGON-RUN", ("One lamp has gone out, and you run with the light for it", "Eine Lampe ist erloschen, und du läufst mit dem Licht zu ihr"))))}
{wide(ctx, "STORY-S19", ("The morning you leave. Your grandfather comes to the gate, and he comes too late", "Der Morgen, an dem ihr aufbrecht. Dein Großvater kommt zum Tor, und er kommt zu spät"))}

{feature(ctx, ("STORY-S13", "DG-01"), ("Under the hill", "Unter dem Hügel"), ("Blood knows blood", "Blut erkennt Blut"), [
    ("The scale has to go to Illyron. On the way a wounded scout warns you not to stop at the hill, and then the cart cannot get past it "
     "after dark. Under the hill lies Ulfar, who carried a shield beside Arcadhos. Something that is not Ulfar has been wearing his body.",
     "Die Schuppe muss nach Illyron. Unterwegs warnt euch ein verwundeter Kundschafter, am Hügel nicht anzuhalten, und dann kommt der "
     "Karren nach Einbruch der Dunkelheit nicht daran vorbei. Unter dem Hügel liegt Ulfar, der neben Arcadhos den Schild trug. Etwas, das "
     "nicht Ulfar ist, trägt seinen Körper."),
    ("When you have freed him, he has one breath left. He looks at the three of you and understands before you do. “Blood knows blood.” Gold, "
     "blue and red light fills the tomb. You can hold only one hand. In the dark you whistle the three notes from home. Two notes answer, "
     "then one, then none. Then the amber closes around you.",
     "Als ihr ihn befreit habt, bleibt ihm ein Atemzug. Er sieht euch drei an und versteht es vor euch. „Blut erkennt Blut.“ Goldenes, "
     "blaues und rotes Licht füllt das Grab. Du kannst nur eine Hand festhalten. Im Dunkeln pfeifst du die drei Töne von zu Hause. Zwei "
     "Töne antworten, dann einer, dann keiner. Dann schließt sich der Bernstein um dich.")])}

{shots(ctx, [*pair(ctx, ("STORY-S14", ("Two hands slip away", "Zwei Hände entgleiten dir")), ("PLACE-L12", ("Four winters in the amber", "Vier Winter im Bernstein")))])}
{two_winters(ctx)}

<h2 style="margin-top:72px;margin-bottom:28px">{t("Pictures from the road", "Bilder von unterwegs")}</h2>
{shots(ctx, slice_shots, style="")}

<h2 style="margin-top:72px">{t("What awaits in the full game", "Was dich im ganzen Spiel erwartet")}</h2>
<div class="prose" style="margin-bottom:28px">
  <p>{t("The vertical slice ends on that hill, and the big story begins. The kingdom is losing its war. In four years the Black Dragon Host "
        "has taken half the east, and everybody who could run has run to Illyron. The city becomes your new home, whether it has room for you "
        "or not. There you really learn your craft, and what woke in you under the hill does not go back to sleep.",
        "Die Vertical Slice endet auf diesem Hügel, und die große Geschichte beginnt. Das Königreich verliert seinen Krieg. In vier Jahren hat "
        "das Heer des Schwarzen Drachen den halben Osten eingenommen, und wer fliehen konnte, ist nach Illyron geflohen. Die Stadt wird dein "
        "neues Zuhause, ob sie Platz für dich hat oder nicht. Dort lernst du dein Handwerk wirklich, und was unter dem Hügel in dir "
        "erwacht ist, schläft nicht wieder ein.")}</p>
  <p>{t("From there the road leads across the whole of Valendhar. You have a piece of amber on a cord, three notes to whistle, and two "
        "friends to look for.",
        "Von dort führt der Weg durch ganz Valendhar. Du hast ein Stück Bernstein an einer Schnur, drei Töne zum Pfeifen und zwei Freunde, die "
        "du suchen musst.")}</p>
</div>
{modes(ctx, [
    (("A city", "Eine Stadt"), ("Illyron", "Illyron"),
     ("Rich, crowded and still polite, for now. People from half the kingdom sleep in its market halls.",
      "Reich, überfüllt und noch höflich, fürs Erste. In ihren Markthallen schlafen Menschen aus dem halben Königreich.")),
    (("A war", "Ein Krieg"), ("The Black Dragon Host", "Das Heer des Schwarzen Drachen"),
     ("An army from the broken lands in the east, and a young king who needs everyone who can stand.",
      "Ein Heer aus den zerbrochenen Ländern im Osten und ein junger König, der jeden braucht, der stehen kann.")),
    (("A search", "Eine Suche"), ("Two friends", "Zwei Freunde"),
     ("Both are gone. Nobody knows where.", "Beide sind fort. Niemand weiß, wohin.")),
])}""")


PAGES = {
    "world/index.html": dict(
        title=("Valendhar", "Valendhar"), kicker=("World", "Welt"),
        lede=("Two moons, five peoples, old forests, and a light that hardens into amber.",
              "Zwei Monde, fünf Völker, alte Wälder und ein Licht, das zu Bernstein wird."),
        banner=["WORLD-BANNER", "BE-01"], body=valendhar),
    "world/story.html": dict(
        title=("The Story", "Die Geschichte"), kicker=("World", "Welt"),
        lede=("Three friends, a burned village, and a hill where somebody has waited for 1,700 years.",
              "Drei Freunde, ein verbranntes Dorf und ein Hügel, unter dem jemand seit 1.700 Jahren wartet."),
        banner=["STORY-S01", "STORY-LAMPS"], body=story),
    "world/elmara.html": dict(
        title=("Elmara", "Elmara"), kicker=("World", "Welt"),
        lede=("A half-timbered border town at the edge of the Wolfwood, with twelve lamps on its wall.",
              "Eine Grenzstadt aus Fachwerk am Rand des Wolfwoods, mit zwölf Lampen auf der Mauer."),
        banner=["HAYN-BANNER", "KA-01"], body=elmara),
    "world/wolfwood.html": dict(
        title=("The Wolfwood", "Der Wolfwood"), kicker=("World", "Welt"),
        lede=("Meadow, beech, spruce, den: the forest gets older the deeper you go.",
              "Wiese, Buche, Fichte, Bau: Der Wald wird älter, je tiefer du gehst."),
        banner=["SD-03", "KA-06"], body=wolfwood),
    "world/road.html": dict(
        title=("The Road to Illyron", "Die Straße nach Illyron"), kicker=("World", "Welt"),
        lede=("A cart to guard, an ambush, a tomb under a hill, and a city at the end.",
              "Ein Karren zum Beschützen, ein Hinterhalt, ein Grab unter einem Hügel und am Ende eine Stadt."),
        banner=["RD-03", "VW-08"], body=road),
    "world/barrow.html": dict(night=True,
        title=("The Wolf's Barrow", "Das Wolfsgrab"), kicker=("Dungeon", "Verlies"),
        lede=("A tomb with a door for giants, and four stretches of dark behind it.", "Ein Grab mit einer Tür für Riesen, und dahinter vier Abschnitte Dunkelheit."),
        banner=["TOMB-DOOR", "DG-01"], body=barrow_page),
}
