"""World: Valendhar, Hayn, the Wolfwood, the road to Frankfurt."""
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
    lede = t("The names you know are still there: Germany, France, England. The others came down among them in one night. Hayn is the smallest dot on the map, right beside Frankfurt. Click the map to look closer.",
             "Die Namen, die du kennst, sind noch da: Deutschland, Frankreich, England. Die anderen sind in einer einzigen Nacht dazwischen gelandet. Hayn ist der kleinste Punkt auf der Karte, gleich neben Frankfurt. Klick auf die Karte, um sie größer zu sehen.")
    return (f'<h2>{title}</h2><p class="lede" style="margin-bottom:28px">{lede}</p>'
            f'<div style="margin-bottom:88px">{ctx.figure(img, title, show_caption=False)}</div>')

def valendhar(ctx):
    t = ctx.t
    return section(f"""
<div class="intro" style="margin-bottom:80px">
  <div class="prose">
    <p class="big">{t("There used to be many Earths, and each of them had a sky to itself. In one night of the year 1241 pieces of the others came "
                      "down on top of ours: mountains, forests, whole cities, and a second moon. The Shumadii have a word for a bone that was broken and has "
                      "healed again, a little crooked. They gave it to the new world. Valendhar.",
                      "Früher gab es viele Erden, und jede hatte ihren eigenen Himmel. In einer einzigen Nacht des Jahres 1241 fielen Stücke der anderen "
                      "auf unsere: Berge, Wälder, ganze Städte und ein zweiter Mond. Die Shumadii haben ein Wort für einen Knochen, der gebrochen war und "
                      "wieder geheilt ist, ein wenig schief. Sie gaben es der neuen Welt. Valendhar.")}</p>
    <p>{t("People simply call it the Night. Germany is still there, or the western half of it, and so are France, England, Spain and Italy. Where "
          "Poland and Hungary used to be lies something else. That was 228 years ago, and people have got used to it, as one gets used to a "
          "crooked door.",
          "Die Leute nennen sie einfach die Nacht. Deutschland gibt es noch, jedenfalls die westliche Hälfte, ebenso Frankreich, England, Spanien "
          "und Italien. Wo früher Polen und Ungarn waren, liegt jetzt etwas anderes. Das ist 228 Jahre her, und man hat sich daran gewöhnt, so wie "
          "man sich an eine schiefe Tür gewöhnt.")}</p>
    <p>{t("The magic here is no gift and no blessing. It lives in everything that grows, and in very old trees it hardens into amber. Everybody uses "
          "it, from the night watchman to the King.",
          "Die Magie ist hier keine Gabe und kein Segen. Sie steckt in allem, was wächst, und in sehr alten Bäumen wird sie hart und zu "
          "Bernstein. Jeder benutzt sie, vom Nachtwächter bis zum König.")}</p>
  </div>
  {facts(ctx, [
      (("The world", "Die Welt"), ("Valendhar, the merged Earth, under two moons", "Valendhar, die verschmolzene Erde, unter zwei Monden")),
      (("The year", "Das Jahr"), ("1469", "1469")),
      (("The kingdom", "Das Königreich"), ("Germany, under old King Lothar", "Deutschland, unter dem alten König Lothar")),
      (("Capital", "Hauptstadt"), ("Frankfurt on the Main, behind the longest ring of lamps there is", "Frankfurt am Main, hinter dem längsten Lampenring, den es gibt")),
      (("Magic", "Magie"), ("Vael, the energy in all living things, kept in amber", "Vael, die Kraft in allem Lebendigen, gespeichert in Bernstein")),
      (("You begin in", "Du beginnst in"), ("Hayn, a small walled town, three hours from Frankfurt", "Hayn, einer kleinen ummauerten Stadt, drei Stunden vor Frankfurt")),
  ])}
</div>
{if_pic(ctx, "PLACE-L02", ("The sky", "Der Himmel"), ("Two moons over Hayn", "Zwei Monde über Hayn"), [
    ("On a clear night you can see them both from the hill above the town. Selvar is the old one, large and pale gold, and bright enough to walk home "
     "by. Helgard came in the Night. You have to look for it: a small dark disc with a line of silver around it. In very old cradle songs there is "
     "only one moon.",
     "In einer klaren Nacht siehst du vom Hügel über der Stadt alle beide. Selvar ist der alte Mond, groß und blassgolden, und hell genug für den "
     "Heimweg. Helgard kam in der Nacht. Ihn musst du suchen: eine kleine dunkle Scheibe mit einem Strich Silber darum. In sehr alten "
     "Wiegenliedern gibt es nur einen Mond."),
    ("People say the ring keeps something in. Watch it for long enough, and for a moment it is gone. The old people say it never used to do that.",
     "Die Leute sagen, der Ring halte etwas fest. Schau lange genug hin, und für einen Moment ist er weg. Die Alten sagen, das habe er früher nie getan.")])}
{world_map(ctx)}
{feature(ctx, ("NP-12", "LIFE-ROOFS"), ("The peoples", "Die Völker"), ("Everybody came from somewhere else", "Alle kamen von woanders her"), [
    ("Very long ago the Aldhar lived here, who had wings and could step from one Earth to another as you step through a door. People took the "
     "bright ones for angels and the black ones for demons. They went to war with each other, and when it was over they were gone. Then came the "
     "Night, and it brought neighbours.",
     "Vor sehr langer Zeit lebten hier die Aldhar. Sie hatten Flügel und konnten von einer Erde zur anderen gehen wie du durch eine Tür. Die hellen "
     "hielt man für Engel und die schwarzen für Dämonen. Sie führten Krieg gegeneinander, und als er vorbei war, waren sie fort. Dann kam die "
     "Nacht, und mit ihr kamen Nachbarn."),
    ("Each people comes from an Earth on which one thing went differently. All of them say that they were here first.",
     "Jedes Volk kommt von einer Erde, auf der eine Sache anders verlaufen ist. Und jedes sagt, es sei zuerst da gewesen.")])}
{modes(ctx, [
    (("Everywhere", "Überall"), ("Humans", "Menschen"),
     ("The largest people, and the ones who were already here. Quick to settle, quicker to quarrel, and good at making a home out of nothing.",
      "Das größte Volk, und das einzige, das schon da war. Schnell sesshaft, noch schneller im Streit und gut darin, aus nichts ein Zuhause zu machen.")),
    (("Ellyrvald", "Ellyrvald"), ("Shumadii", "Shumadii"),
     ("Tall, with pointed ears and several hundred years to live. On their Earth the winters were long. A sworn word counts more for them than a law. In Hayn, Mira has been the new herbalist for forty years.",
      "Groß, mit spitzen Ohren und mehreren Hundert Jahren Lebenszeit. Auf ihrer Erde waren die Winter lang. Ein geschworenes Wort zählt für sie mehr als ein Gesetz. In Hayn ist Mira seit vierzig Jahren die neue Kräuterfrau.")),
    (("The Weeping Wood", "Der Weinende Wald"), ("Caithians", "Caithianer"),
     ("Cat ears, a long tail, and better hearing than you would like. Most of them live high up in the oldest trees there are. A few have found that a town has roofs.",
      "Katzenohren, ein langer Schwanz und ein besseres Gehör, als dir lieb ist. Die meisten leben hoch oben in den ältesten Bäumen, die es gibt. Ein paar haben entdeckt, dass eine Stadt Dächer hat.")),
    (("The Shardlands", "Die Scherbenlande"), ("Dharcons", "Dharconen"),
     ("Broad, tough people with small horns. After the old war they were left with the worst land, broken and poisoned. For thirty years now they have been the enemy.",
      "Ein breites, zähes Volk mit kleinen Hörnern. Nach dem alten Krieg blieb ihnen das schlechteste Land, zerbrochen und vergiftet. Seit dreißig Jahren sind sie der Feind.")),
    (("Gone", "Fort"), ("Aldhar", "Aldhar"),
     ("The winged people, whom others took for angels and demons. Their ruins still stand, with doors that are far too high and towers without stairs.",
      "Das geflügelte Volk, das man für Engel und Dämonen hielt. Seine Ruinen stehen noch, mit viel zu hohen Türen und Türmen ohne Treppen.")),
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
    ("The most important amber hangs in plain iron lanterns. A ward lamp keeps things where they belong. The dead stay in their graves, "
     "shades stay outside, and the land stays put, for the pieces have not healed well, and where nobody keeps a lamp a meadow can be gone in the "
     "morning. Wolves and bandits walk straight past it.",
     "Der wichtigste Bernstein hängt in schlichten Eisenlaternen. Eine Schutzlampe hält die Dinge dort, wo sie hingehören. Die Toten bleiben "
     "in ihren Gräbern, Schatten bleiben draußen, und das Land bleibt liegen. Die Stücke sind nämlich nicht gut verheilt, und wo niemand eine Lampe "
     "hütet, kann am Morgen eine Wiese fehlen. Wölfe und Banditen gehen einfach daran vorbei.")],
    flip=True)}
{shots(ctx, [
    ("OBJ-O01", ("Raw amber as it comes out of a brook, and a piece worn on a cord", "Roher Bernstein, wie er aus einem Bach kommt, und ein Stück an einer Schnur")),
    ("OBJ-O02", ("Ward lamps: one burns, one is dying, one is spent. The big one hangs on the wall", "Schutzlampen: Eine brennt, eine erlischt, eine ist verbraucht. Die große hängt an der Mauer")),
])}
{feature(ctx, "RD-01", ("The kingdom", "Das Königreich"), ("Germany", "Deutschland"), [
    ("Germany ends sooner than it used to. In the Night its eastern half was torn off and other pieces came down there, and people call that country "
     "the Lost Provinces. For thirty years there has been a war along the border. Old King Lothar sits in Frankfurt, in a city that quarrels about "
     "the price of lamps.",
     "Deutschland hört früher auf als einst. In der Nacht wurde seine östliche Hälfte abgerissen, andere Stücke kamen dort herunter, und die Leute "
     "nennen dieses Land die Verlorenen Provinzen. Seit dreißig Jahren ist an der Grenze Krieg. Der alte König Lothar sitzt in Frankfurt, in einer "
     "Stadt, die sich über den Preis von Lampen streitet."),
    ("Far in the west, where Portugal was, lies another kingdom: Arcadhia, with its white port of Askadhar and a light in every window. You will see "
     "it in a later chapter. Until then you have to take our word for it.",
     "Weit im Westen, wo einmal Portugal war, liegt ein anderes Königreich: Arcadhia, mit seiner weißen Hafenstadt Askadhar und Licht in jedem "
     "Fenster. Du siehst es in einem späteren Kapitel. Bis dahin musst du es uns einfach glauben.")])}
{feature(ctx, ("PLACE-L05", "OH-GATE"), ("The capital", "Die Hauptstadt"), ("Frankfurt on the Main", "Frankfurt am Main"), [
    ("Frankfurt was here before the Night, and says so. A long stone bridge crosses the Main to Sachsenhausen. Highest of all stands the Temple of "
     "Arcadhos, a round hall of pale stone with a roof like two folded wings. It honours a hero, and nobody prays there.",
     "Frankfurt war schon vor der Nacht da und sagt das auch. Eine lange Steinbrücke führt über den Main nach Sachsenhausen. Am höchsten steht der "
     "Tempel des Arcadhos, eine runde Halle aus hellem Stein mit einem Dach wie zwei gefaltete Flügel. Er ehrt einen Helden, und gebetet wird dort "
     "nicht."),
    ("A wide ring of earth walls and hedges, the Ramparts, guards the land around the city, with four hundred lamps and a knight and a mage at every "
     "post. Chapter 1 ends on the last hill before the river, at the Sachsenhausen Watchtower.",
     "Ein weiter Ring aus Erdwällen und Hecken, die Landwehr, schützt das Land um die Stadt, mit vierhundert Lampen und einem Ritter und einem Magier "
     "an jedem Posten. Kapitel 1 endet auf dem letzten Hügel vor dem Fluss, an der Sachsenhäuser Warte.")], flip=True)}
{shots(ctx, [
    ("PLACE-L06", ("Inside the Temple. The glass is dull from all the hands of people who made a wish", "Im Tempel. Das Glas ist matt von den Händen all derer, die sich hier etwas gewünscht haben")),
    ("STORY-S16", ("From the Sachsenhausen Watchtower you see the bridge, the river and the whole city", "Von der Sachsenhäuser Warte siehst du die Brücke, den Fluss und die ganze Stadt")),
])}
{feature(ctx, "KA-03", ("Old roads", "Alte Wege"), ("The Rune Portals", "Die Runenportale"), [
    ("Beside some of the old roads stand round stone platforms with faint blue glyphs, and above each one floats a rough block of stone. "
     "People say the winged ones built them. Only a few still work.",
     "Neben manchen alten Straßen stehen runde Steinplattformen mit schwach blauen Glyphen, und über jeder schwebt ein grober "
     "Steinblock. Die Leute sagen, die Geflügelten hätten sie gebaut. Nur wenige funktionieren noch."),
    ("The one outside Hayn is dark most of the time. When it lights up, somebody has come from Cortona or Ilvaren. Your own way home "
     "is on foot.",
     "Das Portal vor Hayn ist die meiste Zeit dunkel. Wenn es aufleuchtet, kommt jemand aus Cortona oder Ilvaren. Du selbst kommst zu "
     "Fuß nach Hause.")])}
</div>
<h2 style="margin-top:56px">{t("Three places to begin", "Drei Orte für den Anfang")}</h2>
<p class="lede" style="margin-bottom:28px">{t("Later your job decides where your story starts. Chapter 1 begins in Hayn.",
                                              "Später entscheidet dein Job, wo deine Geschichte beginnt. Kapitel 1 beginnt in Hayn.")}</p>
{modes(ctx, [
    (("Germany", "Deutschland"), ("Hayn", "Hayn"),
     ("A walled town of woodcutters, hunters and craftspeople. Home of the Paladin, the Ranger, the White Mage and the Elementalist.",
      "Eine ummauerte Stadt der Holzfäller, Jäger und Handwerker. Heimat von Paladin, Ranger, Weißmagier und Elementarist.")),
    (("The League", "Der Bund"), ("Cortona", "Cortona"),
     ("A sun-coloured city in Tuscany, full of duellists, bankers and free companies. It belongs to no king and says so often.",
      "Eine sonnenfarbene Stadt in der Toskana, voller Duellanten, Bankiers und freier Kompanien. Sie gehört keinem König und sagt das oft.")),
    (("The Shumadii", "Die Shumadii"), ("Ilvaren", "Ilvaren"),
     ("A harbour of tall timber halls in Ellyrvald, between glaciers and cold water, where Scandinavia was. They forgive slowly there and forget nobody.",
      "Ein Hafen mit hohen Holzhallen in Ellyrvald, zwischen Gletschern und kaltem Wasser, wo einmal Skandinavien war. Dort verzeiht man langsam und vergisst niemanden.")),
])}
{shots(ctx, [
    ("PLACE-L08", ("Cortona: a greeting in the duelling court, and the bets are already placed", "Cortona: der Gruß im Duellhof, und die Wetten sind schon abgeschlossen")),
    ("PLACE-L09", ("Ilvaren, below the glacier", "Ilvaren, unter dem Gletscher")),
], style="margin-top:28px")}
<h2 style="margin-top:88px">{t("What people believe", "Was die Leute glauben")}</h2>
<div class="prose">
  <p>{t("After the Night there were strange stars and a second moon, and people held on to the one thing up there that was still the same. This is read aloud in every village chapel, and most children can say it backwards:",
        "Nach der Nacht gab es fremde Sterne und einen zweiten Mond, und die Leute hielten sich an das Einzige dort oben, was noch dasselbe war. Das wird in jeder Dorfkapelle vorgelesen, und die meisten Kinder können es rückwärts aufsagen:")}</p>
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
    (("The town", "Die Stadt"), (f'<a href="{ctx.url("world/hayn.html")}">Hayn</a>',) * 2,
     ("Half-timbered houses, four guilds, a forge, an inn and a captain with too few people.",
      "Fachwerkhäuser, vier Gilden, eine Schmiede, ein Gasthaus und ein Hauptmann mit zu wenig Leuten.")),
    (("The forest", "Der Wald"), (f'<a href="{ctx.url("world/wolfwood.html")}">{t("The Wolfwood", "Der Wolfwood")}</a>',) * 2,
     ("From sunny meadow to the wolf den, each part darker than the last.",
      "Von der sonnigen Wiese bis zum Wolfsbau, jeder Teil dunkler als der vorige.")),
    (("The road", "Die Straße"), (f'<a href="{ctx.url("world/road.html")}">{t("The Road to Frankfurt", "Die Straße nach Frankfurt")}</a>',) * 2,
     ("A milestone, a stone bridge, an ambush, and a tomb under a hill.",
      "Ein Meilenstein, eine Steinbrücke, ein Hinterhalt und ein Grab unter einem Hügel.")),
])}""")


def day_block(ctx):
    from components import daytime
    d = daytime(ctx, [("ACT-KA-01", ("Midday", "Mittag")), ("DAY-MORNING", ("Morning", "Morgen")), ("DAY-EVENING", ("Evening", "Abend")), ("DAY-NIGHT", ("Night", "Nacht")),
                      ("DAY-SPRING", ("Spring", "Frühling")), ("DAY-WINTER", ("Winter", "Winter"))], ("The main street of Hayn", "Die Hauptgasse von Hayn"))
    return f"""<div class="day-block"><h2>{ctx.t("The same street, all day and all year", "Dieselbe Gasse, den ganzen Tag und das ganze Jahr")}</h2>
<p class="lede">{ctx.t("The town keeps its own hours. Stalls open, lamps are lit, and snow stays on the roofs until somebody sweeps it off.",
                       "Die Stadt hat ihren eigenen Takt. Stände öffnen, Lampen werden angezündet, und der Schnee bleibt auf den Dächern, bis ihn jemand fegt.")}</p>{d}</div>""" if d else ""


def hayn(ctx):
    t = ctx.t
    return section(f"""
<div class="intro" style="margin-bottom:80px">
  <div class="prose">
    <p class="big">{t("A small town in the King's Three-Oaks forest, with half-timbered houses behind an oval stone wall. The milestone at the last orchard says "
                      "“Frankfurt, 3 hours”. Hayn is warm, stubborn and a little smoky, and everybody knows everybody's business and calls it concern.",
                      "Eine kleine Stadt im Dreieichenwald des Königs, mit Fachwerkhäusern hinter einer ovalen Steinmauer. Auf dem Meilenstein am letzten Obstgarten "
                      "steht „Frankfurt, 3 Stunden“. Hayn ist warm, stur und ein wenig verraucht, und jeder weiß alles über jeden und nennt das Anteilnahme.")}</p>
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
      (("Lives on", "Lebt von"), ("Timber, fields and the road to Frankfurt", "Holz, Feldern und der Straße nach Frankfurt")),
  ])}
</div>
{feature(ctx, "KA-01", ("The main street", "Die Hauptgasse"), ("Up the hill to the square", "Den Hügel hinauf zum Platz"), [
    ("From the South Gate a cobbled street climbs gently north. It bends a little on the way, so the square reveals itself "
     "rather than appearing at the end of a corridor. The forge glows on the left.",
     "Vom Südtor steigt eine gepflasterte Gasse sanft nach Norden an. Unterwegs biegt sie leicht ab, sodass sich der Platz erst "
     "nach und nach zeigt, statt am Ende eines Korridors zu stehen. Links glüht die Schmiede.")])}
{day_block(ctx)}
{feature(ctx, "VL-02", ("The wall", "Die Mauer"), ("Keep the lamp", "Hüte die Lampe"), [
    ("Twelve ward lamps burn on the town wall, each with a piece of real amber behind the glass. They keep things where they belong. Four "
     "times a year a cart brings new amber, and lately that has not been enough. From up here you can see the lamps of Frankfurt at night. The city "
     "has plenty, and needs every piece for itself.",
     "Auf der Stadtmauer brennen zwölf Schutzlampen, jede mit einem Stück echtem Bernstein hinter dem Glas. Sie halten die Dinge dort, "
     "wo sie hingehören. Viermal im Jahr bringt ein Karren neuen Bernstein, und seit Kurzem reicht das nicht mehr. Von hier oben siehst du nachts die "
     "Lampen von Frankfurt. Die Stadt hat genug davon und braucht jedes Stück selbst."),
    ("When a lamp is spent, its amber is grey as ash. Hayn does not throw it away. It goes on a shelf in the chapel of the Sun, beside the "
     "name of somebody it once burned for. The shelves are nearly full.",
     "Ist eine Lampe verbraucht, ist ihr Bernstein grau wie Asche. Hayn wirft sie nicht weg. Sie kommt in der Kapelle der Sonne auf ein "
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
{feature(ctx, "KA-08", ("After dark", "Nach Einbruch der Dunkelheit"), ("Hayn at night", "Hayn bei Nacht"), [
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
    [("Forge", "Schmiede"), "Hermann", ("Weapons, armour, pelts, forging", "Waffen, Rüstung, Felle, Schmieden")],
    [("Barracks & Training Yard", "Kaserne & Übungsplatz"), "Bron", ("Paladin guild", "Paladin-Gilde")],
    [("Hunters' Lodge", "Jägerhütte"), "Hagen", ("Ranger guild and archery range", "Ranger-Gilde und Bogenschießplatz")],
    [("Herbalist's House & Spring Shrine", "Kräuterhaus & Quellschrein"), "Mira", ("White Mage guild, herbs, alchemy", "Weißmagier-Gilde, Kräuter, Alchemie")],
    [("Elwyn's Tower", "Elwyns Turm"), "Elwyn", ("Elementalist guild and rune circle", "Elementaristen-Gilde und Runenkreis")],
    [("Inn: the Wolf's Rest", "Gasthaus: Zur Wolfsrast"), ("The innkeeper", "Der Wirt"), ("Return point, food", "Rückkehrpunkt, Essen")],
    [("General store", "Krämerladen"), ("The storekeeper", "Der Krämer"), ("Potions, supplies, bags", "Tränke, Vorräte, Taschen")],
    [("Chapel of the Sun", "Kapelle der Sonne"), ("Keeper Ambrose", "Lampenhüter Ambrose"), ("The shelves of lamps and names", "Die Regale mit Lampen und Namen")],
    [("North Gate & Watchtower", "Nordtor & Wachturm"), ("The guards", "Die Wachen"), ("The road to Frankfurt and the way into the Wolfwood", "Die Straße nach Frankfurt und der Weg in den Wolfwood")],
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
    ("The wild part of the King's Three-Oaks forest: about a square kilometre north and west of the town, laid out in rings. Near the "
     "wall it is sunny and safe; further in, the trees get older and taller and the wolves get bolder.",
     "Der wilde Teil des Dreieichenwalds: etwa ein Quadratkilometer nördlich und westlich der Stadt, in Ringen angelegt. Nahe der Mauer "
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
    ("SD-02", t("Hagen's hunting stand in the beech forest", "Hagens Hochsitz im Buchenwald")),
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
        (("North Gate", "Nordtor"), ("The big gate toward Frankfurt. The merchant's cart waits here.", "Das große Tor Richtung Frankfurt. Hier wartet der Händlerkarren.")),
        (("Milestone and wayside shrine", "Meilenstein und Wegschrein"), ("“Frankfurt, 3 hours.” Gravel, two worn tracks with grass between them, tall beeches on either side.", "„Frankfurt, 3 Stunden.“ Kies, zwei ausgefahrene Spuren mit Gras dazwischen, hohe Buchen zu beiden Seiten.")),
        (("The stone bridge", "Die Steinbrücke"), ("A small arch over a brook.", "Ein kleiner Bogen über einen Bach.")),
        (("The ambush point", "Der Hinterhalt"), ("An overturned cart and scattered crates. Two waves to survive.", "Ein umgestürzter Karren und verstreute Kisten. Zwei Wellen zu überleben.")),
        (("The wounded scout", "Der verwundete Kundschafter"), ("He has seen what walks on the hill. His advice: do not stop there.", "Er hat gesehen, was auf dem Hügel umgeht. Sein Rat: Haltet dort nicht an.")),
        (("The dungeon entrance", "Der Verlieseingang"), ("An overgrown stone archway into a hillside, carved with wolf heads.", "Ein überwucherter Steinbogen in einen Hang, mit eingemeißelten Wolfsköpfen.")),
        (("The Sachsenhausen Watchtower", "Die Sachsenhäuser Warte"), ("The end of Chapter 1, with Frankfurt below.", "Das Ende von Kapitel 1, mit Frankfurt darunter.")),
    ]
    return section(f"""
{feature(ctx, "VW-08", ("Leaving Hayn", "Hayn verlassen"), ("A cart, a merchant and a black scale", "Ein Karren, ein Händler und eine schwarze Schuppe"), [
    ("Once the Alpha is dead, Captain Roland sends a cart to Frankfurt. It takes a black scale from the forest to people who may know what it "
     "is, and it is to bring back new amber for the lamps. Joren guards it, Liora will choose the amber, and you walk beside them. It is three hours. You mean to be there at noon.",
     "Sobald der Alpha tot ist, schickt Hauptmann Roland einen Karren nach Frankfurt. Er bringt eine schwarze Schuppe aus dem Wald zu Leuten, "
     "die vielleicht wissen, was sie ist, und soll neuen Bernstein für die Lampen zurückbringen. Joren bewacht ihn, Liora sucht den "
     "Bernstein aus, und du gehst neben ihnen her. Es sind drei Stunden. Mittags wollt ihr da sein."),
    ("The merchant, Jakob Stroll, is afraid of everything and drives on anyway. The road is quiet for a while.",
     "Der Händler, Jakob Stroll, hat vor allem Angst und fährt trotzdem weiter. Eine Weile lang ist die Straße ruhig.")])}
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
    ("It is the tomb of Ulfar, who carried a shield beside the hero Arcadhos 1,700 years ago. The halls are far too high for humans, because "
     "they were built for somebody who could fly. The people he had helped to free swore to keep his lamps burning and called themselves the "
     "Wolf Vigil. Today nobody remembers them, but their dead still stand guard.",
     "Es ist das Grab von Ulfar, der vor 1.700 Jahren neben dem Helden Arcadhos den Schild trug. Die Hallen sind viel zu hoch für Menschen, "
     "denn sie wurden für jemanden gebaut, der fliegen konnte. Die Leute, die er mit befreit hatte, schworen, seine Lampen am Brennen zu "
     "halten, und nannten sich die Wolfswacht. Heute erinnert sich niemand mehr an sie, aber ihre Toten halten noch immer Wache.")],
    flip=True)}
</div>
{mini_bosses(ctx)}
{barrow(ctx)}
{road_end(ctx)}""")


def road_end(ctx):
    pics = shots(ctx, [
        ("STORY-S16", ("From the Sachsenhausen Watchtower you see the bridge, the river and the whole city", "Von der Sachsenhäuser Warte siehst du die Brücke, den Fluss und die ganze Stadt")),
        ("PLACE-L05", ("The Temple of Arcadhos, the highest roof in Frankfurt", "Der Tempel des Arcadhos, das höchste Dach von Frankfurt")),
    ], style="margin-top:28px")
    return f'<h2 style="margin-top:72px">{ctx.t("Where the road ends", "Wo die Straße endet")}</h2>{pics}' if pics else ""


def mini_bosses(ctx):
    """The three mini bosses on the way to the Warden; story in _Docs/Story/Compiled/25_Characters.md, Part B (24 Dec 2026)."""
    t = ctx.t
    k = ("On the way to the Warden", "Auf dem Weg zum Wächter")
    when = ("About 220 years ago", "Vor etwa 220 Jahren")
    night = [
        ("One night a hired company came up the hill road. They wanted the amber in hundreds of lamps. The huntsman of the Wolf Vigil blew his "
         "horn, and a hundred people from Hayn and the farms came running. The company did not get in. None of the hundred went home.",
         "Eines Nachts kam eine angeheuerte Kompanie die Hügelstraße herauf. Sie wollte den Bernstein aus Hunderten von Lampen. Der Jäger der "
         "Wolfswacht blies sein Horn, und hundert Menschen aus Hayn und von den Höfen kamen gerannt. Die Kompanie kam nicht hinein. Von den "
         "hundert ging keiner nach Hause.")]
    winter = [
        ("One keeper was left. She carved every name into the wall and kept the lamps burning alone for one winter. Then the oil ran out, and "
         "that was the end of the Vigil. All of them still do their duty, and all of them do it wrong.",
         "Eine Hüterin blieb übrig. Sie ritzte jeden Namen in die Wand und hielt die Lampen einen Winter lang allein am Brennen. Dann ging das "
         "Öl aus, und das war das Ende der Wolfswacht. Sie alle tun noch immer ihre Pflicht, und sie alle tun sie falsch.")]
    if ctx.has("STORY-HORN"):
        past = (feature(ctx, "STORY-HORN", when, ("The night of the horn", "Die Nacht des Horns"), night)
                + feature(ctx, "STORY-LAMPS", ("The winter after it", "Der Winter danach"), ("One keeper left", "Eine Hüterin bleibt"), winter, flip=True))
    else:
        past = feature(ctx, "STORY-LAMPS", when, ("The night and the winter", "Die Nacht und der Winter"), night + winter, flip=True)
    return (f'<h2 style="margin-top:72px;margin-bottom:28px">{t("The horn, the hundred and the names", "Das Horn, die Hundert und die Namen")}</h2>'
            + past
            + feature(ctx, "DG-GERWIN" if ctx.has("DG-GERWIN") else "EN-10-P", k, ("Garrick the Huntsman", "Garrick der Jäger"), [
                ("He blew his horn that night until it broke. Now he lies by the door with his hounds Griff, Hask and old True in the arches "
                 "around him, and guards the way in. He does not know that what he fears is already inside.",
                 "In jener Nacht blies er sein Horn, bis es zerbrach. Jetzt liegt er an der Tür, in den Bögen um ihn herum seine Hunde Griff, "
                 "Hask und der alte True, und bewacht den Eingang. Er weiß nicht, dass das, wovor er sich fürchtet, längst drinnen ist.")])
            + feature(ctx, "DG-COLOSSUS" if ctx.has("DG-COLOSSUS") else "EN-11-P", k, ("The Bone Colossus", "Der Knochenkoloss"), [
                ("A hundred people answered a horn one night, and none of them went home. Their bones were laid in one place, because no one "
                 "could tell them apart. Something in the dark has picked them all up at once.",
                 "Hundert Menschen folgten eines Nachts einem Horn, und keiner von ihnen kam nach Hause. Ihre Gebeine wurden an einem Ort "
                 "bestattet, weil niemand sie mehr auseinanderhalten konnte. Etwas im Dunkeln hat sie alle auf einmal aufgehoben.")], flip=True)
            + feature(ctx, "DG-MARGARETHE" if ctx.has("DG-MARGARETHE") else "EN-12-P", k, ("Margery Venn, the Last Keeper", "Margery Venn, die letzte Hüterin"), [
                ("The last name on the altar of the Wolf Vigil. Margery was a weaver from Hayn, and she knew every name on the walls by heart. "
                 "Once she kept the lamps. Now she puts them out, one after another.",
                 "Der letzte Name auf dem Altar der Wolfswacht. Margery war eine Weberin aus Hayn und kannte jeden Namen an den Wänden auswendig. "
                 "Einst hütete sie die Lampen. Jetzt löscht sie sie, eine nach der anderen.")]))


def barrow(ctx):
    t = ctx.t
    rooms = [(i, t(*c)) for i, c in [
        ("DG-02", ("The first pack, in the entrance hall", "Das erste Rudel in der Eingangshalle")),
        ("DG-03", ("The bridge: skeleton archers and a bone wolf over the chasm", "Die Brücke: Skelettbogenschützen und ein Knochenwolf über dem Abgrund")),
        ("DG-07", ("The Wolf Vigil's altar, and a sealed door that starts to open", "Der Altar der Wolfswacht und eine versiegelte Tür, die sich öffnet")),
        ("DG-04", ("The Barrow Warden wakes: step out of the line of its blow", "Der Hügelgrabwächter erwacht: Raus aus der Bahn seines Hiebs")),
        ("DG-05", ("Phase two: the wolf spirit breaks free", "Phase zwei: Der Wolfsgeist bricht hervor")),
        ("DG-06", ("Back into the light, out through the tunnel to the road", "Zurück ins Licht, durch den Tunnel hinaus zur Straße")),
    ] if ctx.has(i)]
    if not rooms:
        return ""
    lede = t("Past the bridge and the vigil chamber waits the Barrow Warden: an old guardian's body, and something else that wears it. "
             "Halfway through the fight the armour cracks and what is inside breaks free.",
             "Hinter der Brücke und der Kammer der Wolfswacht wartet der Hügelgrabwächter: der Körper eines alten Wächters und etwas "
             "anderes, das ihn trägt. Mitten im Kampf bricht die Rüstung auf, und was in ihr steckt, kommt frei.")
    return (f'<h2 style="margin-top:72px">{t("Inside the barrow", "Im Hügelgrab")}</h2>'
            f'<p class="lede" style="margin-bottom:28px">{lede}</p>'
            + ctx.gallery(rooms, "gallery-3 gallery-169"))


def two_winters(ctx):
    amber = [
    ("Cracks run through the gold, and somebody catches you. “Good. You're breathing. That's the hard part, the rest is walking.” Lyvara is "
     "a priestess and healer of the Temple of Arcadhos. She talks a lot, and she needs some time before she tells you: four winters have "
     "passed, and you have not aged a day.",
     "Risse laufen durch das Gold, und jemand fängt dich auf. „Gut. Du atmest. Das war der schwere Teil, der Rest ist Laufen.“ Lyvara ist "
     "Priesterin und Heilerin des Tempels des Arcadhos. Sie redet viel, und sie braucht eine Weile, bis sie es dir sagt: Vier Winter sind "
     "vergangen, und du bist keinen Tag älter geworden.")]
    city = [
    ("Joren and Liora are gone. Nobody knows where. King Lothar has fallen, and the throne is empty. On the last hill stands a watchtower that was not "
     "there when you set out, and its guard has never heard your name. Below lies Frankfurt, full of refugees, and above it flickers the ring of the "
     "small moon.",
     "Joren und Liora sind fort. Niemand weiß, wohin. König Lothar ist gefallen, und der Thron ist leer. Auf dem letzten Hügel steht ein Wachturm, den "
     "es nicht gab, als ihr aufgebrochen seid, und der Posten dort hat deinen Namen noch nie gehört. Unten liegt Frankfurt voller Flüchtlinge, und "
     "darüber flackert der Ring des kleinen Mondes.")]
    if ctx.has("STORY-S15"):
        return (feature(ctx, "STORY-S15", ("1473", "1473"), ("Four winters", "Vier Winter"), amber)
                + feature(ctx, ("STORY-S16", "OH-GATE"), ("The last hill", "Der letzte Hügel"), ("Frankfurt below, the ring above", "Unten Frankfurt, oben der Ring"), city, flip=True))
    return feature(ctx, "OH-GATE", ("1473", "1473"), ("Four winters", "Vier Winter"), amber + city)


def story(ctx):
    t = ctx.t
    slice_shots = [
        ("STORY-02", ("On the road to Frankfurt, the cart is ambushed", "Auf der Straße nach Frankfurt wird der Karren überfallen")),
        ("RD-04", ("The wounded scout, and his warning about the hill", "Der verwundete Kundschafter und seine Warnung vor dem Hügel")),
        ("DG-07", ("The altar of the Wolf Vigil, who once kept the lamps", "Der Altar der Wolfswacht, die einst die Lampen hütete")),
        ("DG-05", ("The Barrow Warden, who is not who he looks like", "Der Hügelgrabwächter, der nicht der ist, nach dem er aussieht")),
    ]
    return section(f"""
<div class="intro" style="margin-bottom:80px">
  <div class="prose">
    <p class="big">{t("On the last warm day of 1465, three children find a piece of raw amber in a brook. All three touch it, and it lights "
                      "up gold, blue and red. That night their village burns.",
                      "Am letzten warmen Tag des Jahres 1465 finden drei Kinder in einem Bach ein Stück rohen Bernstein. Alle drei fassen es "
                      "an, und es leuchtet auf: golden, blau und rot. In dieser Nacht brennt ihr Dorf.")}</p>
    <p>{t("Joren and his sister Liora flee with their father to Hayn, the last town that still lets people from the east in. The third child is sent far away, with no proper "
          "goodbye. Only the grandfather knows why. The third child is you, and four years later you come home.",
          "Joren und seine Schwester Liora fliehen mit ihrem Vater nach Hayn, in die letzte Stadt, die noch Leute aus dem Osten hereinlässt. Das dritte Kind wird weit fortgeschickt, ohne "
          "richtigen Abschied. Nur der Großvater weiß, warum. Das dritte Kind bist du, und vier Jahre später kommst du nach Hause.")}</p>
    <p>{t("This page tells the story of Chapter 1 to its end. If you would rather play it first, stop here.",
          "Diese Seite erzählt die Geschichte von Kapitel 1 bis zum Schluss. Wenn du sie lieber zuerst spielen willst, hör hier auf.")}</p>
  </div>
  {facts(ctx, [
      (("The year", "Das Jahr"), ("1469, four years after the fire", "1469, vier Jahre nach dem Brand")),
      (("The kingdom", "Das Königreich"), ("Germany, thirty years into a border war", "Deutschland, seit dreißig Jahren im Grenzkrieg")),
      (("You", "Du"), ("Almost eighteen, and set on becoming an adventurer", "Fast achtzehn und fest entschlossen, Abenteurer zu werden")),
      (("Your friends", "Deine Freunde"), ("Joren and Liora, brother and sister", "Joren und Liora, Bruder und Schwester")),
      (("In the sky", "Am Himmel"), ("Two moons, and a silver ring that has begun to flicker", "Zwei Monde und ein silberner Ring, der zu flackern beginnt")),
  ])}
</div>

{if_pic(ctx, "PLACE-L03", ("1465", "1465"), ("Oldmere", "Oldmere"), [
    ("Fifteen low timber houses, a wooden bridge and a mill wheel, eight days east of Hayn. It came down with the pieces from elsewhere, and told the first clerk that it had always been there. A village too small for any tax list. "
     "Everybody knew everybody, and there was nothing to steal.",
     "Fünfzehn niedrige Holzhäuser, eine Holzbrücke und ein Mühlrad, acht Tage östlich von Hayn. Es kam mit den Stücken von anderswo herunter und erzählte dem ersten Schreiber, es sei schon immer da gewesen. Ein Dorf, zu klein für jede Steuerliste. "
     "Jeder kannte jeden, und zu stehlen gab es nichts."),
    ("The three of you still see it the way it was on that last warm day.",
     "Ihr drei seht es noch immer so vor euch, wie es an diesem letzten warmen Tag war.")], flip=True)}

{feature(ctx, "LIFE-STORY", ("Long ago", "Vor langer Zeit"), ("The way they tell it in Hayn", "Wie man es in Hayn erzählt"), [
    ("Angels, they say, and the black ones were the others. They called themselves the Aldhar. They built towers without stairs, and they fetched "
     "slaves from other Earths to carry the stones. Then the Silver Clans wanted to let the slaves go, and the Black Clans did not. They fought about it for "
     "more than a hundred years, until the hero Arcadhos ended it.",
     "Engel, sagt man, und die schwarzen waren die anderen. Sie selbst nannten sich die Aldhar. Sie bauten Türme ohne Treppen, und zum "
     "Steineschleppen holten sie Sklaven von anderen Erden. Dann wollten die Silbernen Clans die Sklaven freilassen und die Schwarzen Clans nicht. Darüber "
     "kämpften sie mehr als hundert Jahre, bis der Held Arcadhos dem ein Ende machte."),
    ("The losers were shut into the small moon, with a silver ring around it so that they would stay there. The winners flew away. Those "
     "they had freed kept the land, the ruins and the songs, and here and there a hill with a hero under it and a promise to keep his lamps "
     "burning. That was about 1,700 years ago. Most people believe half of it.",
     "Die Verlierer wurden in den kleinen Mond gesperrt, mit einem silbernen Ring darum, damit sie dort bleiben. Die Sieger flogen fort. "
     "Den Befreiten blieben das Land, die Ruinen und die Lieder, und hier und da ein Hügel mit einem Helden darunter und dem Versprechen, "
     "seine Lampen am Brennen zu halten. Das ist etwa 1.700 Jahre her. Die meisten glauben die Hälfte davon.")])}

{feature(ctx, ("STORY-S02", "VL-02"), ("Hayn, 1469", "Hayn, 1469"), ("One gate, one night", "Ein Tor, eine Nacht"), [
    ("Two hundred and twenty-eight years after the Night, you walk into Hayn with everything you own on your back, and your friends left yesterday. They are out with the lamp cart, twelve "
     "days on the road. “You've waited four years,” says the smith, their father. “You'll live.” So you join one of the four guilds, take "
     "small jobs and learn the names of a whole town.",
     "Zweihundertachtundzwanzig Jahre nach der Nacht kommst du mit allem, was du besitzt, auf dem Rücken nach Hayn, und deine Freunde sind gestern aufgebrochen. Sie sind mit dem "
     "Lampenkarren unterwegs, zwölf Tage lang. „Du hast vier Jahre gewartet“, sagt der Schmied, ihr Vater. „Du wirst es überleben.“ Also "
     "trittst du einer der vier Gilden bei, übernimmst kleine Aufträge und lernst die Namen einer ganzen Stadt."),
    ("Then a cart rolls up with five children on it and no driver. Behind it come two hundred people from the border villages, who have found every other gate shut, Frankfurt's too. This one stays "
     "shut while four guild masters argue. You are too new to have quarrelled with anybody, so you carry the messages. Each guild knows one "
     "thing that makes no sense alone. On one table, together, it does. The gate opens, and that night four guilds stand on one wall.",
     "Dann rollt ein Karren heran, mit fünf Kindern darauf und ohne Kutscher. Dahinter kommen zweihundert Menschen aus den Grenzdörfern. "
     "Sie haben jedes andere Tor verschlossen gefunden, auch das von Frankfurt. Auch dieses bleibt zu, während vier Gildenmeister streiten. Du bist zu neu, um dich schon mit jemandem zerstritten zu haben, also trägst "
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
{wide(ctx, "STORY-S19", ("The morning you leave. Your grandfather comes to the gate, and he comes too late", "Der Morgen, an dem ihr aufbrecht. Dein Großvater kommt zum Tor, und er kommt zu spät"))}

{feature(ctx, ("STORY-S13", "DG-01"), ("Under the hill", "Unter dem Hügel"), ("Blood knows blood", "Blut erkennt Blut"), [
    ("Wolves come out of the Wolfwood. They are singed, and they are not hunting, they are running. Deep in the forest the trees are burned "
     "in a way Joren knows, and under them lies a black scale as big as your palm. The three of you promise each other to find out who "
     "burned your home.",
     "Aus dem Wolfwood kommen Wölfe. Ihr Fell ist versengt, und sie jagen nicht, sie fliehen. Tief im Wald sind Bäume auf eine Art "
     "verbrannt, die Joren kennt, und darunter liegt eine schwarze Schuppe, so groß wie deine Handfläche. Ihr drei versprecht euch "
     "herauszufinden, wer euer Zuhause verbrannt hat."),
    ("The scale has to go to Frankfurt. On the way a wounded scout warns you not to stop at the hill, and then the cart cannot get past it "
     "after dark. Under the hill lies Ulfar, who carried a shield beside Arcadhos. Something that is not Ulfar has been wearing his body.",
     "Die Schuppe muss nach Frankfurt. Unterwegs warnt euch ein verwundeter Kundschafter, am Hügel nicht anzuhalten, und dann kommt der "
     "Karren nach Einbruch der Dunkelheit nicht daran vorbei. Unter dem Hügel liegt Ulfar, der neben Arcadhos den Schild trug. Etwas, das "
     "nicht Ulfar ist, trägt seinen Körper."),
    ("When you have freed him, he has one breath left. He looks at the three of you and understands before you do. “Blood knows blood.” Gold, "
     "blue and red light fills the tomb. You can hold only one hand. In the dark you whistle the three notes from home. Two notes answer, "
     "then one, then none. Then the amber closes around you.",
     "Als ihr ihn befreit habt, bleibt ihm ein Atemzug. Er sieht euch drei an und versteht es vor euch. „Blut erkennt Blut.“ Goldenes, "
     "blaues und rotes Licht füllt das Grab. Du kannst nur eine Hand festhalten. Im Dunkeln pfeifst du die drei Töne von zu Hause. Zwei "
     "Töne antworten, dann einer, dann keiner. Dann schließt sich der Bernstein um dich.")], flip=True)}

{shots(ctx, [*pair(ctx, ("STORY-S14", ("Two hands slip away", "Zwei Hände entgleiten dir")), ("PLACE-L12", ("Four winters in the amber", "Vier Winter im Bernstein")))])}
{two_winters(ctx)}

<h2 style="margin-top:72px;margin-bottom:28px">{t("Pictures from the road", "Bilder von unterwegs")}</h2>
{shots(ctx, slice_shots, style="")}

<h2 style="margin-top:72px">{t("What awaits in the next chapters", "Was dich in den nächsten Kapiteln erwartet")}</h2>
<div class="prose" style="margin-bottom:28px">
  <p>{t("Chapter 1 ends on that hill, and the big story begins. The kingdom is losing its war. In four years the Black Dragon Host "
        "has taken half the east, and everybody who could run has run to Frankfurt. The city becomes your new home, whether it has room for you "
        "or not. There you really learn your craft, and what woke in you under the hill does not go back to sleep.",
        "Kapitel 1 endet auf diesem Hügel, und die große Geschichte beginnt. Das Königreich verliert seinen Krieg. In vier Jahren hat "
        "das Heer des Schwarzen Drachen den halben Osten eingenommen, und wer fliehen konnte, ist nach Frankfurt geflohen. Die Stadt wird dein "
        "neues Zuhause, ob sie Platz für dich hat oder nicht. Dort lernst du dein Handwerk wirklich, und was unter dem Hügel in dir "
        "erwacht ist, schläft nicht wieder ein.")}</p>
  <p>{t("From there the road leads across the whole of Valendhar. You have a piece of amber on a cord, three notes to whistle, and two "
        "friends to look for.",
        "Von dort führt der Weg durch ganz Valendhar. Du hast ein Stück Bernstein an einer Schnur, drei Töne zum Pfeifen und zwei Freunde, die "
        "du suchen musst.")}</p>
</div>
{modes(ctx, [
    (("A city", "Eine Stadt"), ("Frankfurt", "Frankfurt"),
     ("Rich, crowded and still polite, for now. People from half the kingdom sleep in its market halls.",
      "Reich, überfüllt und noch höflich, fürs Erste. In ihren Markthallen schlafen Menschen aus dem halben Königreich.")),
    (("A war", "Ein Krieg"), ("The Black Dragon Host", "Das Heer des Schwarzen Drachen"),
     ("An army from the broken lands in the east, and a kingdom without a king that needs everyone who can stand.",
      "Ein Heer aus den zerbrochenen Ländern im Osten und ein Königreich ohne König, das jeden braucht, der stehen kann.")),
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
    "world/hayn.html": dict(
        title=("Hayn", "Hayn"), kicker=("World", "Welt"),
        lede=("A half-timbered town in the King's Three-Oaks forest, with twelve lamps on its wall and Frankfurt in sight.",
              "Eine Fachwerkstadt im Dreieichenwald des Königs, mit zwölf Lampen auf der Mauer und Frankfurt in Sichtweite."),
        banner=["HAYN-BANNER", "KA-01"], body=hayn),
    "world/wolfwood.html": dict(
        title=("The Wolfwood", "Der Wolfwood"), kicker=("World", "Welt"),
        lede=("Meadow, beech, spruce, den: the forest gets older the deeper you go.",
              "Wiese, Buche, Fichte, Bau: Der Wald wird älter, je tiefer du gehst."),
        banner=["SD-03", "KA-06"], body=wolfwood),
    "world/road.html": dict(
        title=("The Road to Frankfurt", "Die Straße nach Frankfurt"), kicker=("World", "Welt"),
        lede=("A cart to guard, an ambush, a tomb under a hill, and a city at the end.",
              "Ein Karren zum Beschützen, ein Hinterhalt, ein Grab unter einem Hügel und am Ende eine Stadt."),
        banner=["RD-03", "VW-08"], body=road),
}
