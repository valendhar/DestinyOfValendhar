"""World: Valendhar, Hayn, the Wolfwood, the road to Frankfurt."""
from components import back, facts, feature, modes, section, table


def valendhar(ctx):
    t = ctx.t
    return section(f"""
<div class="intro" style="margin-bottom:80px">
  <div class="prose">
    <p class="big">{t("Valendhar is a medieval Germany that never was: the United German Kingdom, ruled from Frankfurt on the Main. "
                      "Most people live by timber, field and trade, and magic is something you meet in a tower or at a shrine, not on the street.",
                      "Valendhar ist ein mittelalterliches Deutschland, das es so nie gab: das Vereinigte Deutsche Königreich, regiert von "
                      "Frankfurt am Main aus. Die meisten Leute leben von Holz, Feld und Handel, und Magie begegnet dir in einem Turm oder "
                      "an einem Schrein, nicht auf der Straße.")}</p>
    <p>{t("Scattered across the land stand the Rune Portals: weathered stone platforms ringed with faint blue glyphs, each with a "
          "rough megalith floating above it. Travellers arrive by them and leave by them. Nobody in Hayn remembers who "
          "built them.",
          "Überall im Land stehen die Runenportale: verwitterte Steinplattformen mit einem Ring aus schwach blauen Glyphen, über denen "
          "jeweils ein roher Monolith schwebt. Reisende kommen durch sie an und reisen durch sie ab. Niemand in Hayn "
          "erinnert sich, wer sie gebaut hat.")}</p>
  </div>
  {facts(ctx, [
      (("The world", "Die Welt"), ("Valendhar", "Valendhar")),
      (("The kingdom", "Das Königreich"), ("The United German Kingdom", "Das Vereinigte Deutsche Königreich")),
      (("Capital", "Hauptstadt"), ("Frankfurt on the Main", "Frankfurt am Main")),
      (("First region", "Erste Region"), ("Hayn, in the king's forest of Three-Oaks", "Hayn im Königsforst Dreieich")),
      (("Neighbours", "Nachbarn"), ("The town of Ysenburg", "Die Stadt Ysenburg")),
      (("Season", "Jahreszeit"), ("Early autumn, late afternoon", "Frühherbst, später Nachmittag")),
      (("Magic", "Magie"), ("Rare in town, stronger in the wild", "Selten in der Stadt, stärker in der Wildnis")),
  ])}
</div>
{feature(ctx, "KA-03", ("Arrival", "Ankunft"), ("The Rune Portal", "Das Runenportal"), [
    ("A circular granite platform twelve metres across, its rim carved with glyphs that glow softly blue. Above its centre, a "
     "rough-hewn stone hangs two metres in the air, with thin blue cracks running through it. This is where every adventurer "
     "in Hayn first sets foot.",
     "Eine runde Granitplattform, zwölf Meter breit, ihr Rand mit Glyphen verziert, die sanft blau leuchten. Über ihrer Mitte "
     "schwebt ein grob behauener Stein zwei Meter in der Luft, durchzogen von feinen blauen Rissen. Hier setzt jeder Abenteurer "
     "in Hayn zum ersten Mal einen Fuß auf den Boden.")])}
{feature(ctx, "BE-01", ("The region", "Die Region"), ("Three-Oaks, the king's forest", "Die Dreieich, der Forst des Königs"), [
    ("South of the river Main lies Three-Oaks, a royal hunting forest. Its name is said to come from three ancient oaks. "
     "Oak and beech woods cover it, broken by wet brook meadows, reed-fringed ponds and wide marshes the foresters call the Bruch, "
     "where the ground stays soft all year. The king's foresters guard the game, and the hunting courts sit in the villages "
     "around the edge.",
     "Südlich des Mains liegt die Dreieich, ein königlicher Jagdforst. Ihr Name soll von drei uralten Eichen stammen. "
     "Eichen- und Buchenwälder bedecken sie, unterbrochen von nassen Bachwiesen, schilfgesäumten Weihern und weiten Sümpfen, "
     "die die Förster das Bruch nennen und wo der Boden das ganze Jahr weich bleibt. Die Förster des Königs hüten das Wild, und "
     "die Jagdgerichte tagen in den Dörfern am Rand."),
    ("Hayn sits in a clearing about 300 by 240 metres on a gentle south-facing slope. A brook comes out of the forest "
     "in the north-west, feeds a mill pond, and runs past the west wall. Wooded ridges rise to the north and west, and the "
     "neighbouring town of Ysenburg lies beyond them.",
     "Hayn liegt auf einer Lichtung von etwa 300 mal 240 Metern an einem sanften Südhang. Ein Bach kommt im Nordwesten "
     "aus dem Wald, speist einen Mühlteich und fließt an der Westmauer vorbei. Im Norden und Westen steigen bewaldete Kämme an, "
     "und dahinter liegt die Nachbarstadt Ysenburg.")],
    flip=True)}
{feature(ctx, "OH-GATE", ("The capital", "Die Hauptstadt"), ("Frankfurt on the Main", "Frankfurt am Main"), [
    ("North of the forest the land opens onto the broad, fertile valley of the Main, with the blue line of the Taunus hills "
     "on the horizon. Frankfurt grew on a low hill at an old ford of the river. A long stone bridge, with mills built against "
     "it, crosses to Sachsenhausen on the south bank, a quarter of fishermen, gardens and orchards, and walls and towers ring "
     "both halves of the city. Above the steep roofs rise the cathedral tower and the king's hall.",
     "Nördlich des Waldes öffnet sich das Land zum breiten, fruchtbaren Tal des Mains, mit der blauen Linie des Taunus am "
     "Horizont. Frankfurt wuchs auf einem flachen Hügel an einer alten Furt des Flusses. Eine lange Steinbrücke, an die Mühlen "
     "gebaut sind, führt hinüber nach Sachsenhausen am Südufer, einem Viertel der Fischer, Gärten und Obstwiesen, und Mauern "
     "und Türme umschließen beide Hälften der Stadt. Über den steilen Dächern ragen der Domturm und die Halle des Königs auf."),
    ("Frankfurt is where the heroes truly learn their craft, in the great houses of their guilds, and where the real "
     "adventure begins. The vertical slice ends on the hill above it, at the Sachsenhausen Watchtower, with the city in view.",
     "In Frankfurt lernen die Helden ihr Handwerk wirklich, in den großen Häusern ihrer Gilden, und hier beginnt das "
     "eigentliche Abenteuer. Die Vertical Slice endet auf dem Hügel darüber, an der Sachsenhäuser Warte, mit der Stadt in Sicht.")])}
{feature(ctx, "MAP-EUROPE-250", ("The map", "Die Karte"), ("Europe in the year 250 of the New Home", "Europa im Jahr 250 der Neuen Heimat"), [
    ("In the west lies the Europe people know: England, France, Italy and the United German Kingdom, from Cologne and Hamburg "
     "to Dresden on its eastern border. East of the kingdom the continent was torn open in the Fall, and new land came down "
     "from other worlds: the ice mountains of Ilvaren, the golden Weeping Wood and, beyond them, the Fallen Land.",
     "Im Westen liegt das Europa, das man kennt: England, Frankreich, Italien und das Vereinigte Deutsche Königreich, von Köln "
     "und Hamburg bis Dresden an seiner Ostgrenze. Östlich des Königreichs wurde der Kontinent im Fall aufgerissen, und neues "
     "Land kam aus anderen Welten herab: die Eisberge von Ilvaren, der goldene Weinende Wald und dahinter das Gefallene Land."),
    ("Between the kingdom and the new lands lie the abandoned provinces, where the old roads break off. Bohemia, Poland and "
     "Hungary now lie far to the east, beyond lands that nobody in Hayn has seen.",
     "Zwischen dem Königreich und den neuen Ländern liegen die verlassenen Provinzen, wo die alten Straßen abbrechen. Böhmen, "
     "Polen und Ungarn liegen jetzt weit im Osten, hinter Ländern, die in Hayn noch niemand gesehen hat.")],
    flip=True)}
<h2 style="margin-top:56px">{t("Explore", "Erkunden")}</h2>
{modes(ctx, [
    (("The town", "Die Stadt"), (f'<a href="{ctx.url("world/hayn.html")}">Hayn</a>',) * 2,
     ("Half-timbered houses, four guilds, a forge, an inn and a captain with too few people.",
      "Fachwerkhäuser, vier Gilden, eine Schmiede, ein Gasthaus und ein Hauptmann mit zu wenig Leuten.")),
    (("The forest", "Der Wald"), (f'<a href="{ctx.url("world/wolfwood.html")}">{t("The Wolfwood", "Der Wolfwood")}</a>',) * 2,
     ("Ten zones from sunny meadow to the wolf den, each darker than the last.",
      "Zehn Zonen von der sonnigen Wiese bis zum Wolfsbau, jede dunkler als die vorige.")),
    (("The road", "Die Straße"), (f'<a href="{ctx.url("world/road.html")}">{t("Road to Frankfurt", "Straße nach Frankfurt")}</a>',) * 2,
     ("A milestone, a stone bridge, an ambush, a dungeon under a hill, and a gate.",
      "Ein Meilenstein, eine Steinbrücke, ein Hinterhalt, ein Verlies unter einem Hügel und ein Tor.")),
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
    <p class="big">{t("A town of German half-timbered houses in the king's forest of Three-Oaks, built behind an oval stone wall "
                      "with towers and gates. Its name means the grove, after the walled court of the king's foresters it grew up around.",
                      "Eine Stadt aus deutschen Fachwerkhäusern im Königsforst Dreieich, gebaut hinter einer ovalen Steinmauer "
                      "mit Türmen und Toren. Ihr Name bedeutet Hain, nach dem umfriedeten Hof der königlichen Förster, um den sie gewachsen ist.")}</p>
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
      (("Landmarks", "Wahrzeichen"), ("Town hall, inn, Elwyn's tower, watchtower", "Rathaus, Gasthaus, Elwyns Turm, Wachturm")),
      (("Lives on", "Lebt von"), ("Timber, fields and the road to Frankfurt", "Holz, Feldern und der Straße nach Frankfurt")),
  ])}
</div>
{feature(ctx, "KA-01", ("The main street", "Die Hauptgasse"), ("Up the hill to the square", "Den Hügel hinauf zum Platz"), [
    ("From the South Gate a cobbled street climbs gently north. It bends a little on the way, so the square reveals itself "
     "rather than appearing at the end of a corridor. The forge glows on the left.",
     "Vom Südtor steigt eine gepflasterte Gasse sanft nach Norden an. Unterwegs biegt sie leicht ab, sodass sich der Platz erst "
     "nach und nach zeigt, statt am Ende eines Korridors zu stehen. Links glüht die Schmiede.")])}
{day_block(ctx)}
{feature(ctx, "KA-02", ("The heart", "Das Herz"), ("Market square and fountain", "Marktplatz und Brunnen"), [
    ("Red sandstone slabs around a nine-metre fountain, where a bronze Forest Warden, the warden of the king's forest, "
     "stands with his hand on a red stag above four bronze stag-head spouts. Six market stalls, a great old linden with the bounty "
     "board, and the town hall on the north side.",
     "Rote Sandsteinplatten um einen neun Meter breiten Brunnen, wo ein bronzener Forstwart, der Hüter des königlichen Waldes, "
     "mit der Hand auf einem Rothirsch über vier bronzenen Hirschkopf-Speiern steht. Sechs Marktstände, eine große alte Linde mit "
     "dem Kopfgeldbrett und im Norden das Rathaus.")], flip=True)}
{feature(ctx, "VW-02", ("Captain Roland's post", "Hauptmann Rolands Posten"), ("Town Hall and Watch House", "Rathaus und Wachhaus"), [
    ("The grandest building in town: an arcade of four sandstone arches below, two richly carved half-timbered floors "
     "above, corner oriels and a slate bell turret. The guard room is at the back.",
     "Das prächtigste Gebäude der Stadt: unten eine Arkade aus vier Sandsteinbögen, darüber zwei reich geschnitzte Fachwerkgeschosse, "
     "Ecktürmchen und ein schiefergedecktes Glockentürmchen. Die Wachstube liegt dahinter.")])}
{feature(ctx, "KA-08", ("After dark", "Nach Einbruch der Dunkelheit"), ("Hayn at night", "Hayn bei Nacht"), [
    ("Lanterns on wet cobbles, candlelight in small leaded windows, the inn spilling light onto the square, and the top of "
     "Elwyn's tower glowing faintly red above the roofs.",
     "Laternen auf nassem Pflaster, Kerzenlicht in kleinen Butzenscheiben, das Gasthaus, das Licht auf den Platz wirft, und die "
     "Spitze von Elwyns Turm, die schwach rot über den Dächern glüht.")], flip=True)}
<h2 style="margin-top:72px">{t("Places in town", "Orte in der Stadt")}</h2>
{table(ctx, [("Place", "Ort"), ("Who", "Wer"), ("Why you go there", "Warum du hingehst")], [
    [("Rune Portal", "Runenportal"), "—", ("Arrival and return point", "Ankunft und Rückkehrpunkt")],
    [("Town Hall & Watch House", "Rathaus & Wachhaus"), ("Captain Roland", "Hauptmann Roland"), ("The main quests", "Die Hauptquests")],
    [("Forge", "Schmiede"), "Hermann", ("Weapons, armour, pelts, forging", "Waffen, Rüstung, Felle, Schmieden")],
    [("Barracks & Training Yard", "Kaserne & Übungsplatz"), "Bron", ("Paladin guild", "Paladin-Gilde")],
    [("Hunters' Lodge", "Jägerhütte"), "Hagen", ("Ranger guild and archery range", "Ranger-Gilde und Bogenschießplatz")],
    [("Herbalist's House & Spring Shrine", "Kräuterhaus & Quellschrein"), "Mira", ("White Mage guild, herbs, alchemy", "Weißmagier-Gilde, Kräuter, Alchemie")],
    [("Elwyn's Tower", "Elwyns Turm"), "Elwyn", ("Elementalist guild and rune circle", "Elementaristen-Gilde und Runenkreis")],
    [("Inn: the Wolf's Rest", "Gasthaus: Zur Wolfsrast"), ("The innkeeper", "Der Wirt"), ("Return point, food", "Rückkehrpunkt, Essen")],
    [("General store", "Krämerladen"), ("The storekeeper", "Der Krämer"), ("Potions, supplies, bags", "Tränke, Vorräte, Taschen")],
    [("North Gate & Watchtower", "Nordtor & Wachturm"), ("The guards", "Die Wachen"), ("The road to Frankfurt and the way into the Wolfwood", "Die Straße nach Frankfurt und der Weg in den Wolfwood")],
])}
<h2 style="margin-top:72px">{t("Around the wall", "Rund um die Mauer")}</h2>
{ctx.gallery([
    ("KA-09", t("Misty dawn at the mill pond", "Nebliger Morgen am Mühlteich")),
    ("VW-09", t("The farmstead and fields", "Der Bauernhof und die Felder")),
    ("VW-03", t("Through the west postern", "Durch die Westpforte")),
], "gallery-3")}""")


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
    ("About a square kilometre of temperate Central European forest north and west of the town, laid out in rings. Near the "
     "wall it is sunny and safe; further in, the trees get older and taller and the wolves get bolder.",
     "Etwa ein Quadratkilometer mitteleuropäischer Mischwald nördlich und westlich der Stadt, in Ringen angelegt. Nahe der Mauer "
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
        (("North Gate", "Nordtor"), ("The big gate toward the capital. The merchant's cart waits here.", "Das große Tor Richtung Hauptstadt. Hier wartet der Händlerkarren.")),
        (("Milestone and wayside shrine", "Meilenstein und Wegschrein"), ("Gravel, two worn tracks with grass between them, tall beeches on either side.", "Kies, zwei ausgefahrene Spuren mit Gras dazwischen, hohe Buchen zu beiden Seiten.")),
        (("The stone bridge", "Die Steinbrücke"), ("A small arch over a brook.", "Ein kleiner Bogen über einen Bach.")),
        (("The ambush point", "Der Hinterhalt"), ("An overturned cart and scattered crates. Two waves to survive.", "Ein umgestürzter Karren und verstreute Kisten. Zwei Wellen zu überleben.")),
        (("The wounded scout", "Der verwundete Kundschafter"), ("He has seen what is under the hill.", "Er hat gesehen, was unter dem Hügel ist.")),
        (("The dungeon entrance", "Der Verlieseingang"), ("An overgrown stone archway into a hillside, carved with wolf heads.", "Ein überwucherter Steinbogen in einen Hang, mit eingemeißelten Wolfsköpfen.")),
        (("The Sachsenhausen Watchtower", "Die Sachsenhäuser Warte"), ("The end of the vertical slice, with Frankfurt below.", "Das Ende der Vertical Slice, mit Frankfurt darunter.")),
    ]
    return section(f"""
{feature(ctx, "VW-08", ("Leaving Hayn", "Hayn verlassen"), ("The road to the capital", "Die Straße zur Hauptstadt"), [
    ("Once the Alpha is dead, Captain Roland asks you to see a merchant safely to Frankfurt. The road is quiet for a while.",
     "Sobald der Alpha tot ist, bittet dich Hauptmann Roland, einen Händler sicher nach Frankfurt zu bringen. Eine Weile lang "
     "ist die Straße ruhig.")])}
<h2 style="margin-top:56px">{t("Along the road", "Entlang der Straße")}</h2>
<ol class="loops loops-3">{"".join(f'<li><span class="loop-label">{ctx.t(*a)}</span><p>{ctx.t(*b)}</p></li>' for a, b in steps)}</ol>
<div style="margin-top:56px">{ctx.gallery([
    ("RD-02", t("The ambush: two waves of bandits at the overturned cart", "Der Hinterhalt: zwei Wellen von Banditen am umgestürzten Karren")),
    ("RD-04", t("The wounded scout points to the arch on the hill", "Der verwundete Kundschafter zeigt auf den Bogen am Hügel")),
], "gallery-2 gallery-169")}</div>
<div style="margin-top:80px">
{feature(ctx, "DG-01", ("Beneath the hill", "Unter dem Hügel"), ("The dungeon", "Das Verlies"), [
    ("Four stretches of halls, a bridge over a chasm, three mini bosses, a round boss chamber, and a tunnel back out to "
     "the road. Best with other players. It is the grave of an old knight, kept by the forgotten Wolf Vigil. Hayn remembers it as a wolf-cult's barrow, and its dead still stand guard.",
     "Vier Abschnitte voller Hallen, eine Brücke über einen Abgrund, drei Zwischenbosse, eine runde Bosskammer und ein Tunnel zurück "
     "zur Straße. Am besten mit anderen Spielern. Es ist das Grab eines alten Ritters, gehütet von der vergessenen Wolfswacht. Hayn erinnert sich daran als Hügelgrab eines Wolfskults, und seine Toten halten noch immer Wache.")],
    flip=True)}
</div>
{mini_bosses(ctx)}
{barrow(ctx)}""")


def mini_bosses(ctx):
    """The three mini bosses on the way to the Warden; story in _Docs/17_Barrow_Mini_Bosses.md (approved 22 Dec 2026)."""
    t = ctx.t
    k = ("On the way to the Warden", "Auf dem Weg zum Wächter")
    more = f'<p><a href="{ctx.url("concept/creatures.html")}">{t("See all their design sheets", "Alle Designblätter ansehen")}</a></p>'
    past = [(i, t(*c)) for i, c in [
        ("STORY-HORN", ("The night of the horn: Gerwin calls the valley to the hill", "Die Nacht des Horns: Gerwin ruft das Tal auf den Hügel")),
        ("STORY-LAMPS", ("The last winter: Margarethe keeps the lamps burning", "Der letzte Winter: Margarethe hält die Lampen am Brennen")),
    ] if ctx.has(i)]
    return (f'<h2 style="margin-top:72px;margin-bottom:28px">{t("The horn, the hundred and the names", "Das Horn, die Hundert und die Namen")}</h2>'
            + (f'<div style="margin-bottom:64px">{ctx.gallery(past, "gallery-2 gallery-169")}</div>' if len(past) == 2 else "")
            + feature(ctx, "DG-GERWIN" if ctx.has("DG-GERWIN") else "EN-10-P", k, ("Gerwin the Huntsman", "Gerwin der Jäger"), [
                ("Sir Wolfram's huntsman lies by the door of his knight's grave, with his hounds in the arches around him. When the brood came "
                 "down the hill road, Gerwin blew his horn until it broke. He still guards the way in. He doesn't know any more what he is "
                 "guarding it from.",
                 "Ritter Wolframs Jäger liegt an der Tür zum Grab seines Ritters, seine Hunde in den Bögen um ihn herum. Als die Brut die "
                 "Hügelstraße herunterkam, blies Gerwin sein Horn, bis es zerbrach. Noch immer bewacht er den Eingang. Wovor, das weiß er nicht mehr.")])
            + feature(ctx, "DG-COLOSSUS" if ctx.has("DG-COLOSSUS") else "EN-11-P", k, ("The Bone Colossus", "Der Knochenkoloss"), [
                ("A hundred people answered a horn one night, and none of them went home. Their bones were laid in one place, because no one "
                 "could tell them apart. Something in the dark has picked them all up at once.",
                 "Hundert Menschen folgten eines Nachts einem Horn, und keiner von ihnen kam nach Hause. Ihre Gebeine wurden an einem Ort "
                 "bestattet, weil niemand sie mehr auseinanderhalten konnte. Etwas im Dunkeln hat sie alle auf einmal aufgehoben.")], flip=True)
            + feature(ctx, "DG-MARGARETHE" if ctx.has("DG-MARGARETHE") else "EN-12-P", k, ("Margarethe Venn, the Last Keeper", "Margarethe Venn, die letzte Hüterin"), [
                ("The last name on the altar of the Wolf Vigil. She kept hundreds of lamps burning alone for one winter, and she knew every "
                 "name on the walls. Now she puts the lights out, one after another.",
                 "Der letzte Name auf dem Altar der Wolfswacht. Einen Winter lang hielt sie ganz allein Hunderte Lampen am Brennen, und sie "
                 "kannte jeden Namen an den Wänden. Jetzt löscht sie die Lichter, eins nach dem anderen.")], extra=more))


def barrow(ctx):
    t = ctx.t
    shots = [(i, t(*c)) for i, c in [
        ("DG-02", ("The first pack, in the entrance hall", "Das erste Rudel in der Eingangshalle")),
        ("DG-03", ("The bridge: skeleton archers and a bone wolf over the chasm", "Die Brücke: Skelettbogenschützen und ein Knochenwolf über dem Abgrund")),
        ("DG-07", ("The Wolf Vigil's altar, and a sealed door that starts to open", "Der Altar der Wolfswacht und eine versiegelte Tür, die sich öffnet")),
        ("DG-04", ("The Barrow Warden wakes: step out of the line of its blow", "Der Hügelgrabwächter erwacht: Raus aus der Bahn seines Hiebs")),
        ("DG-05", ("Phase two: the wolf spirit breaks free", "Phase zwei: Der Wolfsgeist bricht hervor")),
        ("DG-06", ("Back into the light, out through the tunnel to the road", "Zurück ins Licht, durch den Tunnel hinaus zur Straße")),
    ] if ctx.has(i)]
    if not shots:
        return ""
    lede = t("Past the bridge and the vigil chamber waits the Barrow Warden, a wolf-skulled guardian in old bronze. "
             "Halfway through the fight its armour cracks and the wolf spirit inside it breaks free.",
             "Hinter der Brücke und der Kammer der Wolfswacht wartet der Hügelgrabwächter, ein Wächter mit Wolfsschädel in altem Bronze. "
             "Mitten im Kampf bricht seine Rüstung auf, und der Wolfsgeist in ihr kommt frei.")
    return (f'<h2 style="margin-top:72px">{t("Inside the barrow", "Im Hügelgrab")}</h2>'
            f'<p class="lede" style="margin-bottom:28px">{lede}</p>'
            + ctx.gallery(shots, "gallery-3 gallery-169"))


def story(ctx):
    t = ctx.t
    slice_shots = [
        ("STORY-01", ("A letter of posting at the South Gate, and Jost, the first friend", "Ein Marschbefehl am Südtor, und Jost, der erste Freund")),
        ("STORY-02", ("On the road to Frankfurt, the cart is ambushed", "Auf der Straße nach Frankfurt wird der Wagen überfallen")),
        ("STORY-03", ("Blood knows blood: every dead lamp in the barrow burns gold", "Blut erkennt Blut: Jede tote Lampe im Hügelgrab brennt golden")),
        ("STORY-04", ("Lyvara, and a staff at the throat", "Lyvara, und ein Stab an der Kehle")),
    ]
    shots = [(i, t(*c)) for i, c in slice_shots]
    return section(f"""
<div class="intro" style="margin-bottom:80px">
  <div class="prose">
    <p class="big">{t("Two hundred and fifty years ago a dragon fell out of the sky, and the world grew around it. "
                      "Destiny of Valendhar begins in a quiet forest town, with a recruit who came to serve a term and go home.",
                      "Vor zweihundertfünfzig Jahren fiel ein Drache vom Himmel, und die Welt wuchs um ihn herum. "
                      "Destiny of Valendhar beginnt in einer stillen Waldstadt, mit einem Rekruten, der gekommen ist, um seine Zeit abzudienen "
                      "und wieder heimzugehen.")}</p>
    <p>{t("A hopeful epic with grim edges: old forests and half-timbered towns, new peoples from other worlds, and a wound in "
          "the sky that everyone in the kingdom has grown up under. This page tells the world's story up to the end of the "
          "vertical slice, and only hints at what comes after.",
          "Ein hoffnungsvolles Epos mit dunklen Rändern: alte Wälder und Fachwerkstädte, neue Völker aus anderen Welten und eine "
          "Wunde am Himmel, unter der jeder im Königreich aufgewachsen ist. Diese Seite erzählt die Geschichte der Welt bis zum Ende "
          "der Vertical Slice und deutet nur an, was danach kommt.")}</p>
  </div>
  {facts(ctx, [
      (("The year", "Das Jahr"), ("250 NH, “of the New Home”", "250 NH, „der Neuen Heimat“")),
      (("The world", "Die Welt"), ("Valendhar, Earth and the lands that fell into it", "Valendhar, die Erde und die Länder, die in sie fielen")),
      (("The kingdom", "Das Königreich"), ("The United German Kingdom, ruled from Frankfurt", "Das Vereinigte Deutsche Königreich, regiert von Frankfurt aus")),
      (("Its patron", "Sein Schutzpatron"), ("Saint Michael the Archangel", "Der heilige Erzengel Michael")),
      (("In the sky", "Am Himmel"), ("The Halo, a black rift ringed with silver", "Der Halo, ein schwarzer Riss mit silbernem Rand")),
  ])}
</div>

<h2>{t("Saint Michael and the dragon", "Der heilige Michael und der Drache")}</h2>
<div class="prose" style="margin-bottom:56px">
  <p>{t("In Valendhar, God and His angels are real. The story never contradicts the faith, but it also never preaches: the faith "
        "lives in the background, in a wayside shrine on the road, a word before a fight, a gesture at a grave. Churches are "
        "places of prayer, not quest hubs.",
        "In Valendhar sind Gott und Seine Engel wirklich. Die Geschichte widerspricht dem Glauben nie, aber sie predigt auch nicht: "
        "Der Glaube lebt im Hintergrund, in einem Bildstock an der Straße, einem Wort vor dem Kampf, einer Geste an einem Grab. "
        "Kirchen sind Orte des Gebets, keine Questzentren.")}</p>
  <p>{t("Long ago there was war in heaven. The great dragon, servant of the Adversary, rose with the angels who followed it, and "
        "the archangel Michael led the host of the faithful against it. The dragon was defeated and cast down, as the old "
        "scriptures tell. Every angel had to choose a side. Most stood with Michael, some went with the dragon and became the "
        "Fallen, and a few refused to choose at all.",
        "Vor langer Zeit gab es Krieg im Himmel. Der große Drache, Diener des Widersachers, erhob sich mit den Engeln, die ihm "
        "folgten, und der Erzengel Michael führte das Heer der Treuen gegen ihn. Der Drache wurde besiegt und hinabgestürzt, wie es "
        "die alten Schriften erzählen. Jeder Engel musste eine Seite wählen. Die meisten standen zu Michael, manche gingen mit dem "
        "Drachen und wurden zu den Gefallenen, und einige wenige weigerten sich, überhaupt zu wählen.")}</p>
  <p>{t("God made many worlds, each with its own people and its own angels, kept apart by walls. Beneath one of them the dragon "
        "was bound with five bindings. In the year that became the first of a new calendar, it broke two of them and struck at "
        "Earth, the world the faithful believe God Himself once walked. Michael's host cast it down a second time.",
        "Gott schuf viele Welten, jede mit ihrem eigenen Volk und ihren eigenen Engeln, getrennt durch Mauern. Unter einer von ihnen "
        "wurde der Drache mit fünf Fesseln gebunden. In dem Jahr, das zum ersten eines neuen Kalenders wurde, zerriss er zwei davon "
        "und schlug nach der Erde, der Welt, auf der nach dem Glauben der Treuen Gott selbst einst wandelte. Michaels Heer stürzte "
        "ihn ein zweites Mal hinab.")}</p>
  <p>{t("This time it fell through the worlds and dragged their lands with it. Since that day Saint Michael has been the "
        "patron of the kingdom. His name is on the knightly Order that holds the borders, his dragon-slaying is carved over old "
        "graves and gates, and when a watch-fire is lit on the Ramparts, it is his name the guards say.",
        "Diesmal stürzte er durch die Welten und riss ihre Länder mit sich. Seit jenem Tag ist der heilige Michael der Schutzpatron "
        "des Königreichs. Sein Name steht über dem Ritterorden, der die Grenzen hält, sein Kampf mit dem Drachen ist über alte "
        "Gräber und Tore gemeißelt, und wenn auf der Landwehr ein Wachfeuer entzündet wird, sprechen die Wachen seinen Namen.")}</p>
</div>

{feature(ctx, "MAP-EUROPE-250", ("Year 1 of the New Home", "Jahr 1 der Neuen Heimat"), ("The Fall, and the world that grew", "Der Sturz, und die Welt, die wuchs"), [
    ("Where the dragon came down, in the east of Europe, the world grew. Land from other worlds came down with it: the "
     "mountain realm of the elf-like Shumadii, the singing forest of the feline Caithians, and the ruined homeland of the "
     "Dharcons, a hard people ruled by fallen angels who pose as their gods. Above the place where the dragon fell, a wound "
     "in the sky still burns: the Halo. Smaller rifts opened all over Europe.",
     "Wo der Drache niederging, im Osten Europas, wuchs die Welt. Land aus anderen Welten kam mit ihm herab: das Bergreich der "
     "elfenhaften Shumadii, der singende Wald der katzenhaften Caithianer und die zerstörte Heimat der Dharconen, eines harten "
     "Volkes, das von gefallenen Engeln beherrscht wird, die sich als seine Götter ausgeben. Über der Stelle, an der der Drache "
     "fiel, brennt noch immer eine Wunde am Himmel: der Halo. Kleinere Risse öffneten sich überall in Europa."),
    ("The Shumadii keep their own covenant with the same God, in sagas and runes that rhyme with the kingdom's faith. They "
     "named the merged world Valendhar, the new home, and the calendar still counts from the Fall.",
     "Die Shumadii halten ihren eigenen Bund mit demselben Gott, in Sagas und Runen, die sich mit dem Glauben des Königreichs "
     "reimen. Sie nannten die verschmolzene Welt Valendhar, die neue Heimat, und der Kalender zählt bis heute vom Sturz an.")])}

{feature(ctx, "OH-GATE", ("The Storm", "Der Sturm"), ("The Ramparts and the Order of Saint Michael", "Die Landwehr und der Orden des heiligen Michael"), [
    ("The Fallen and the dragon's brood came with the lands, and whole provinces in the east were lost. The great cities held "
     "behind their Ramparts: rings of earth walls, farmsteads and watchtowers, warded by the first Magi and manned by "
     "the new Order of Saint Michael, founded in Frankfurt. Frankfurt's ring was the first and the model for all the others.",
     "Die Gefallenen und die Brut des Drachen kamen mit den Ländern, und ganze Provinzen im Osten gingen verloren. Die großen "
     "Städte hielten sich hinter ihrer Landwehr: Ringen aus Wällen, Höfen und Wachtürmen, den Warten, geschützt von den ersten "
     "Magiern und bemannt vom neuen Orden des heiligen Michael, gegründet in Frankfurt. Frankfurts Ring war der erste und das "
     "Vorbild für alle anderen."),
    ("When the Storm was over, the surviving cities united under Frankfurt's king as the United German Kingdom. Everyone "
     "learned to draw on vael, the life-energy woven into all creation, stored in amber and set into Artifacts. About a "
     "century later a knight of Hayn, Sir Wolfram, fell fighting the brood and was buried under a hill. His comrades kept "
     "lamps burning in his grave until they died out, and the town forgot why.",
     "Als der Sturm vorüber war, vereinten sich die überlebenden Städte unter Frankfurts König zum Vereinigten Deutschen "
     "Königreich. Alle lernten, Vael zu nutzen, die Lebenskraft, die in alle Schöpfung gewoben ist, gespeichert in Bernstein und "
     "gefasst in Artefakte. Etwa ein Jahrhundert später fiel ein Ritter aus Hayn, Sir Wolfram, im Kampf gegen die Brut und wurde "
     "unter einem Hügel begraben. Seine Gefährten hielten in seinem Grab Lampen am Brennen, bis sie selbst starben und die Stadt "
     "vergaß, warum.")],
    flip=True)}

<h2 style="margin-top:72px">{t("250 NH: Blood knows blood", "250 NH: Blut erkennt Blut")}</h2>
<div class="prose" style="margin-bottom:28px">
  <p>{t("The vertical slice. The brood is stirring again, and far in the east a warlord gathers an army under the Black "
        "Dragon Banner. In Hayn, nobody has heard of it yet. You step off the floating stone of a Rune Portal as a recruit of "
        "the Rampart Guard, with a letter of posting and a plan to serve your term. You choose a discipline, learn to draw on vael, "
        "and help the Watch with wolves that have come too far out of the Wolfwood.",
        "Die Vertical Slice. Die Brut regt sich wieder, und weit im Osten sammelt ein Kriegsherr ein Heer unter dem Banner des "
        "Schwarzen Drachen. In Hayn hat davon noch niemand gehört. Du trittst als Rekrut der Landwehr vom schwebenden Stein eines "
        "Runenportals, mit einem Marschbefehl und dem Plan, deine Zeit abzudienen. Du wählst eine Disziplin, lernst Vael zu nutzen "
        "und hilfst der Wache gegen Wölfe, die zu weit aus dem Wolfwood gekommen sind.")}</p>
  <p>{t("The wolves are not the problem. Something has driven them out of the deep wood, and it left a black scale behind. "
        "Escorting a merchant with the captain's report to Frankfurt, you are sent under a hill where the dead have started to "
        "walk at dusk. In the deepest chamber you free Sir Wolfram from what held him. With his last breath the old knight "
        "looks at you and knows you: blood knows blood. His Artifact turns gold in your hand, every dead lamp in the barrow "
        "lights at once, and you fall.",
        "Die Wölfe sind nicht das Problem. Etwas hat sie aus dem tiefen Wald getrieben, und es hat eine schwarze Schuppe "
        "zurückgelassen. Als du einen Händler mit dem Bericht des Hauptmanns nach Frankfurt begleitest, wirst du unter einen Hügel "
        "geschickt, wo die Toten in der Dämmerung zu wandeln begonnen haben. In der tiefsten Kammer befreist du Sir Wolfram von "
        "dem, was ihn festhielt. Mit seinem letzten Atemzug sieht der alte Ritter dich an und erkennt dich: Blut erkennt Blut. "
        "Sein Artefakt wird in deiner Hand golden, jede tote Lampe im Hügelgrab entzündet sich zugleich, und du stürzt.")}</p>
  <p>{t("You wake with a staff at your throat. Lyvara, a young Shumadii healer of the Order, saw the hill light up and came in. "
        "At first light the two of you reach the Sachsenhausen Watchtower and look down on Frankfurt. Nobody is waiting, and nobody "
        "knows what happened under the hill. Not yet.",
        "Du erwachst mit einem Stab an der Kehle. Lyvara, eine junge Shumadii-Heilerin des Ordens, sah den Hügel aufleuchten und "
        "kam herein. Im ersten Licht erreicht ihr beide die Sachsenhäuser Warte und blickt auf Frankfurt hinab. Niemand wartet, "
        "und niemand weiß, was unter dem Hügel geschehen ist. Noch nicht.")}</p>
</div>
{ctx.gallery(shots, "gallery-2 gallery-169")}

<h2 style="margin-top:72px">{t("What awaits in the full game", "Was dich im ganzen Spiel erwartet")}</h2>
<div class="prose" style="margin-bottom:28px">
  <p>{t("The vertical slice ends where the real adventure begins. In the full game Frankfurt becomes your home: the great "
        "houses of the guilds where you truly learn your craft, the newcomers' quarters of Shumadii and Caithians, and the "
        "trials that wait outside the walls. What woke in you under the hill does not stay quiet. Old Artifacts answer your "
        "touch, and people start to notice, some of them to help you and some to use you.",
        "Die Vertical Slice endet dort, wo das eigentliche Abenteuer beginnt. Im ganzen Spiel wird Frankfurt deine Heimat: die "
        "großen Häuser der Gilden, in denen du dein Handwerk wirklich lernst, die Viertel der Neuankömmlinge, Shumadii und "
        "Caithianer, und die Prüfungen vor den Mauern. Was unter dem Hügel in dir erwacht ist, bleibt nicht still. Alte Artefakte "
        "antworten auf deine Berührung, und die Leute beginnen, es zu bemerken, manche, um dir zu helfen, und manche, um dich zu "
        "benutzen.")}</p>
  <p>{t("From Frankfurt the road leads east, over the mountains of the Shumadii and into lands no one in Hayn has seen. The "
        "war comes closer, the Halo burns brighter, and you learn why the dragon's bindings matter, and what it costs to keep "
        "them. Lyvara and the friends you make in Hayn walk much of that road with you. Whose blood you carry is the question "
        "the whole story keeps asking.",
        "Von Frankfurt führt die Straße nach Osten, über die Berge der Shumadii und in Länder, die in Hayn noch niemand gesehen "
        "hat. Der Krieg kommt näher, der Halo brennt heller, und du erfährst, warum die Fesseln des Drachen wichtig sind und was "
        "es kostet, sie zu halten. Lyvara und die Freunde, die du in Hayn gewinnst, gehen einen großen Teil dieses Weges mit dir. "
        "Wessen Blut du trägst, ist die Frage, die die ganze Geschichte immer wieder stellt.")}</p>
</div>
{modes(ctx, [
    (("A city to call home", "Eine Stadt als Heimat"), ("Frankfurt on the Main", "Frankfurt am Main"),
     ("Guild halls, the newcomers' quarters and the first trials beyond the walls.",
      "Gildenhäuser, die Viertel der Neuankömmlinge und die ersten Prüfungen vor den Mauern.")),
    (("A journey east", "Eine Reise nach Osten"), ("Into the lands that fell", "In die Länder, die fielen"),
     ("Mountain longhalls, singing forests and the edge of the blight.",
      "Langhäuser in den Bergen, singende Wälder und der Rand der Fäule.")),
    (("A question", "Eine Frage"), ("Blood knows blood", "Blut erkennt Blut"),
     ("What woke under the hill, and who else is looking for it.",
      "Was unter dem Hügel erwacht ist, und wer sonst danach sucht.")),
])}""")


def plants(ctx):
    from components import T as _T, catalog as _catalog
    import nature_data

    def group(key, title, intro, rows, cls):
        rows = [r for r in rows if ctx.has(r[0])]
        return f'<div class="sheet-block" id="{key}"><h2>{_T(ctx, title)}</h2><p class="lede">{_T(ctx, intro)}</p>{_catalog(ctx, rows, cls)}</div>' if rows else ""
    return section(group("trees", ("Trees", "Bäume"), ("The wood changes as you walk: birch at the edge, beech and oak within, spruce where it gets dark.",
                                                      "Der Wald ändert sich, während du gehst: Birken am Rand, Buchen und Eichen drinnen, Fichten dort, wo es dunkel wird."), nature_data.TREES, "catalog-trees")
                   + group("plants", ("Flowers, herbs and mushrooms", "Blumen, Kräuter und Pilze"), ("Some to pick, some to eat, and a few to leave exactly where they are.",
                                                                                                "Manche zum Pflücken, manche zum Essen, und ein paar, die man besser genau dort lässt, wo sie sind."), nature_data.PLANTS, ""), "beasts")


PAGES = {
    "world/index.html": dict(
        title=("Valendhar", "Valendhar"), kicker=("World", "Welt"),
        lede=("A medieval Germany that never was: old forests, walled towns and the floating stones that bring travellers in.",
              "Ein mittelalterliches Deutschland, das es nie gab: alte Wälder, ummauerte Städte und die schwebenden Steine, die Reisende herbringen."),
        banner=["WORLD-BANNER", "BE-01"], body=valendhar),
    "world/story.html": dict(
        title=("The Story", "Die Geschichte"), kicker=("World", "Welt"),
        lede=("Saint Michael, a fallen dragon, a world that grew, and a recruit who wakes something under a hill.",
              "Der heilige Michael, ein gestürzter Drache, eine Welt, die wuchs, und ein Rekrut, der unter einem Hügel etwas weckt."),
        banner=["STORY-BANNER", "STORY-03"], body=story),
    "world/hayn.html": dict(
        title=("Hayn", "Hayn"), kicker=("World", "Welt"),
        lede=("A half-timbered town behind a stone wall, in the king's forest of Three-Oaks.",
              "Eine Fachwerkstadt hinter einer Steinmauer, im Königsforst Dreieich."),
        banner=["HAYN-BANNER", "KA-01"], body=hayn),
    "world/wolfwood.html": dict(
        title=("The Wolfwood", "Der Wolfwood"), kicker=("World", "Welt"),
        lede=("Meadow, beech, spruce, den: the forest gets older the deeper you go.",
              "Wiese, Buche, Fichte, Bau: Der Wald wird älter, je tiefer du gehst."),
        banner=["SD-03", "KA-06"], body=wolfwood),
    "world/road.html": dict(
        title=("Road to Frankfurt", "Straße nach Frankfurt"), kicker=("World", "Welt"),
        lede=("A cart to guard, an ambush, a dungeon under a hill, and a gate at the end.",
              "Ein Karren zum Beschützen, ein Hinterhalt, ein Verlies unter einem Hügel und am Ende ein Tor."),
        banner=["RD-03", "VW-08"], body=road),
    "world/plants.html": dict(
        title=("Trees & Plants", "Bäume & Pflanzen"), kicker=("World", "Welt"),
        lede=("What grows between the town wall and the dark of the spruce.", "Was zwischen der Stadtmauer und dem Dunkel der Fichten wächst."),
        banner=["WOOD-CLEARING", "KA-06"], body=plants),
}
