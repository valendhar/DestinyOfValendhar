"""The Journey: the fifteen stops, the quest chain, the Alpha fight."""
import importlib.util
from pathlib import Path

from components import T, back, facts, feature, modes, quote, section, table

# Reuse the act list from the home page so the two never drift apart.
_spec = importlib.util.spec_from_file_location("home_acts", Path(__file__).with_name("home.py"))
_home = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_home)
ACTS = _home.ACTS

# What each stop teaches, and its picture
STOPS = [
    (("ACT-CART-RIDE",), ("A salt cart in the rain, an arrow, and a pole to hit somebody with. The first fights, a ring of old stones and three steps to Elmara.",
               "Ein Salzkarren im Regen, ein Pfeil und eine Stange zum Zuschlagen. Die ersten Kämpfe, ein Ring aus alten Steinen und drei Schritte bis Elmara.")),
    (("JRN-PORTAL", "KA-03"), ("Spawn at the floating stone, learn to move, look around and read the first signpost.",
               "Du erscheinst am schwebenden Stein, lernst dich zu bewegen, umzusehen und liest den ersten Wegweiser.")),
    (("QS-02", "VW-02"), ("Report to Captain Roland under the town-hall arcade. Dialogue, the quest log and the tracker.",
               "Melde dich bei Hauptmann Roland unter den Arkaden des Rathauses. Gespräche, Questlog und Questanzeige.")),
    (("JOB-WM-3", "VW-04"), ("Visit the four guilds and choose your first job. Your trainer hands you a weapon, armour and your first two abilities.",
               "Besuche die vier Gilden und wähle deinen ersten Job. Dein Trainer gibt dir eine Waffe, Rüstung und deine ersten zwei Fähigkeiten.")),
    (("JOB-PAL-3", "VW-05"), ("Target a dummy, use your abilities, defeat a sparring partner, and reach level 2.",
               "Nimm eine Übungspuppe ins Ziel, setz deine Fähigkeiten ein, besiege einen Übungsgegner und erreiche Stufe 2.")),
    (("QS-05", "KA-05"), ("Gather Silverleaf in the meadow outside the north gate, before any wolf shows up.",
               "Sammle Silberblatt auf der Wiese vor dem Nordtor, bevor sich ein Wolf zeigt.")),
    (("STORY-S03",), ("Two hundred refugees come down the east road, and the town shuts its gate. Your guild has a task outside the wall.",
               "Zweihundert Flüchtlinge kommen die Oststraße herunter, und die Stadt schließt ihr Tor. Deine Gilde hat einen Auftrag vor der Mauer.")),
    (("STORY-S07",), ("Forty raiders with ladders. Hold the road, clear the wall-walk and defeat Captain Rusk before he takes a lamp. The first fight for up to four players.",
               "Vierzig Räuber mit Leitern. Haltet die Straße, räumt den Wehrgang und besiegt Hauptmann Rusk, bevor er eine Lampe mitnimmt. Der erste Kampf für bis zu vier Spieler.")),
    (("QS-06", "KA-06"), ("Grey wolves in packs of two and three, a wild boar that charges. Loot, experience and pelts for the smith.",
               "Graue Wölfe in Rudeln zu zweit und zu dritt, ein Wildschwein, das angreift. Beute, Erfahrung und Felle für den Schmied.")),
    (("QS-08", "KA-04"), ("Sell pelts, forge Wolfhide Bracers, brew Healing Draughts, and find the scout's satchel at the ruined watchtower.",
               "Verkaufe Felle, schmiede Wolfsleder-Armschienen, braue Heiltränke und finde die Tasche des Kundschafters am verfallenen Wachturm.")),
    (("JRN-ALPHA", "KA-07"), ("Dark wolves in the spruce, then the Alpha in its den: telegraphs, summoned wolves and a frenzy at the end.",
               "Dunkle Wölfe in den Fichten, dann der Alpha in seinem Bau: Bodenmarkierungen, herbeigerufene Wölfe und am Ende eine Raserei.")),
    (("ACT-DRAGON-SAWMILL",), ("Four lamps in a dark field, and a town that counts aloud. At nine you have to stand in the light.",
               "Vier Lampen auf einem dunklen Feld und eine Stadt, die laut zählt. Bei neun musst du im Licht stehen.")),
    (("RD-01", "VW-08"), ("Escort a merchant's cart out of the North Gate, then hold off two waves of ambushers.",
               "Begleite einen Händlerkarren aus dem Nordtor und wehre dann zwei Wellen von Angreifern ab.")),
    (("DG-02", "DG-01"), ("A wounded scout warns you about the hill. The dead in its halls, three mini bosses, a two-phase boss, and a way back out to the road.",
               "Ein verwundeter Kundschafter warnt dich vor dem Hügel. Die Toten in seinen Hallen, drei Zwischenbosse, ein Boss mit zwei Phasen und ein Weg zurück zur Straße.")),
    (("STORY-S16", "ACT-WARTE-ARRIVAL"), ("Follow the last stretch of road up to the Southbank Watchtower, where Illyron lies below and the vertical slice ends.",
                 "Folge dem letzten Stück Straße hinauf zum Wachturm am Südufer, wo Illyron unter dir liegt und die Vertical Slice endet.")),
]


# the stops that have a page of their own
MORE = {"The last cart": "journey/the-last-cart.html", "The closed gate": "journey/the-closed-gate.html", "The night on the wall": "journey/the-closed-gate.html",
        "The Alpha": "journey/the-alpha.html", "The dragon": "journey/the-dragon.html", "The road to Illyron": "world/road.html", "Beneath the hill": "world/barrow.html"}
MORE_LABEL = {"The last cart": ("See how the game begins", "So beginnt das Spiel"), "The closed gate": ("Read about the refugees", "Mehr über die Flüchtlinge"),
              "The night on the wall": ("Read about the attack", "Mehr über den Angriff"), "The Alpha": ("Study the Alpha", "Den Alpha kennenlernen"),
              "The dragon": ("Learn the children's game", "Das Kinderspiel lernen"), "The road to Illyron": ("Follow the road", "Der Straße folgen"),
              "Beneath the hill": ("Go into the barrow", "Ins Hügelgrab gehen")}


def path_page(ctx):
    t = ctx.t
    oq, cq = t("“", "„"), t("”", "“")
    rows = []
    for k, ((act, name, line, kind), (img, what)) in enumerate(zip(ACTS, STOPS)):
        extra = f'<p class="wp-line" style="margin-top:6px">{oq}{T(ctx, line)}{cq}</p>'
        if name[0] in MORE:
            extra += f'<p style="margin:14px 0 0"><a class="text-link" href="{ctx.url(MORE[name[0]])}">{T(ctx, MORE_LABEL[name[0]])}</a></p>'
        rows.append(f'<div id="act-{k}" class="quest-stop" style="scroll-margin-top:90px">'
                    + feature(ctx, img, act, name, [what], flip=k % 2 == 1, extra=extra) + '</div>')
    return section(f"""
<div class="intro" style="margin-bottom:80px">
  <p class="big">{t("The vertical slice is one road, walked in fifteen stops, "
                    "and every stop teaches one new thing.",
                    "Die Vertical Slice ist eine Straße in fünfzehn Stationen, "
                    "und jede Station bringt dir eine neue Sache bei.")}</p>
  {facts(ctx, [
      (("Levels", "Stufen"), ("1 to 10; about 8 at the Alpha, 10 after the dungeon", "1 bis 10, etwa 8 beim Alpha, 10 nach dem Verlies")),
      (("Quests", "Quests"), ("37 main quests and nine on the side", "37 Hauptquests und neun nebenbei")),
      (("Bosses", "Bosse"), ("Foreman Sedge, Captain Rusk, the Alpha, the dragon and the Barrow Warden", "Vorarbeiterin Sedge, Hauptmann Rusk, der Alpha, der Drache und der Hügelgrabwächter")),
  ])}
</div>
{"".join(rows)}""")


# names and order: _Docs/Story/Compiled/29_Questline_Plan.md (the last dragon quest is listed without its real name)
QUESTS = [
    ("The Last Cart", "Der letzte Karren", "Save the horse, climb to the old stones and step through.", "Rette das Pferd, steig zu den alten Steinen hinauf und geh hindurch."),
    ("The Road Home", "Der Weg nach Hause", "Read the letter and walk to the South Gate.", "Lies den Brief und geh zum Südtor."),
    ("Twelve Days", "Zwölf Tage", "Go to the forge and ask for your friends.", "Geh zur Schmiede und frag nach deinen Freunden."),
    ("A Calling", "Eine Berufung", "Visit the guild masters and choose a guild.", "Besuche die Gildenmeister und wähle eine Gilde."),
    ("First Lessons", "Erste Lektionen", "Train with your master and beat the sparring dummy.", "Trainiere bei deinem Meister und besiege die Übungspuppe."),
    ("Small Jobs", "Kleine Aufträge", "Gather six Silverleaf at the forest edge for Mira.", "Sammle sechs Silberblatt am Waldrand für Mira."),
    ("Three Tasks and a Goose", "Drei Aufgaben und eine Gans", "Drive three boars out of the orchard. Watch out for the goose.", "Vertreib drei Wildschweine aus dem Obstgarten. Hüte dich vor der Gans."),
    ("The Cart Without a Driver", "Der Karren ohne Kutscher", "Walk the east road and lead the horse home.", "Geh die Oststraße entlang und führ das Pferd nach Hause."),
    ("Four Answers", "Vier Antworten", "Listen in the gatehouse and take Roland's order.", "Hör im Torhaus zu und nimm Rolands Auftrag an."),
    ("Your Guild's Task", "Der Auftrag deiner Gilde", "Go out for your guild and bring back what you find.", "Geh für deine Gilde hinaus und bring mit, was du findest."),
    ("The Table", "Der Tisch", "Bring four guild masters to one table.", "Bring vier Gildenmeister an einen Tisch."),
    ("By Daylight", "Bei Tageslicht", "Stand at the gate when it opens.", "Steh am Tor, wenn es sich öffnet."),
    ("The Night on the Wall", "Die Nacht auf der Mauer", "Protect the south lamp and defeat Captain Rusk.", "Beschütze die Südlampe und besiege Hauptmann Rusk."),
    ("Four Marks", "Vier Zeichen", "Meet the masters at the gatepost.", "Triff die Meister am Torpfosten."),
    ("The Lamp Cart", "Der Lampenkarren", "Go to the Rune Portal, and wait.", "Geh zum Runenportal und warte."),
    ("The Cold Lamp", "Die kalte Lampe", "Hold the ladder for Liora and test the lamps on the wall.", "Halt Liora die Leiter und prüf die Lampen auf der Mauer."),
    ("The Three of Oldmere", "Die drei aus Oldmere", "Follow a light over the roofs.", "Folge einem Licht über die Dächer."),
    ("The Night Round", "Die Nachtrunde", "Lie down on the wall with your friends, and hope to be wrong.", "Leg dich mit deinen Freunden auf die Mauer und hoffe, dass ihr euch irrt."),
    ("The Buyer", "Der Käufer", "Hide at the mill and catch whoever buys stolen light.", "Versteck dich an der Mühle und stell den, der gestohlenes Licht kauft."),
    ("Keep the Lamp", "Hüte die Lampe", "Collect what the town can spare and light the lamps again.", "Sammle, was die Stadt entbehren kann, und zünde die Lampen wieder an."),
    ("Eighteen", "Achtzehn", "Lay the table for five, and sit down.", "Deck den Tisch für fünf und setz dich."),
    ("Cull the Pack", "Dünn das Rudel aus", "Drive off six wolves with Joren and Liora.", "Vertreib mit Joren und Liora sechs Wölfe."),
    ("Pelts for the Smith", "Felle für den Schmied", "Bring Harlan five wolf pelts.", "Bring Harlan fünf Wolfsfelle."),
    ("Gear Up", "Ausrüsten", "Craft Wolfhide Bracers and equip a forged weapon.", "Stell Wolfsleder-Armschienen her und rüste eine geschmiedete Waffe aus."),
    ("Bitter Remedy", "Bittere Arznei", "Brew three Healing Draughts at Mira's table.", "Braue drei Heiltränke an Miras Tisch."),
    ("The Old Watchtower", "Der alte Wachturm", "Look for Tam, the scout, at the ruined tower.", "Such am verfallenen Turm nach Tam, dem Kundschafter."),
    ("Darker Woods", "Dunklere Wälder", "Defeat four dark wolves in the deep wood.", "Besiege vier dunkle Wölfe im tiefen Wald."),
    ("The Alpha", "Der Alpha", "Enter the wolf den and defeat the Alpha.", "Betritt den Wolfsbau und besiege den Alpha."),
    ("Where It Sleeps", "Wo es schläft", "Follow Calder, and go back quietly.", "Folge Calder und geh leise wieder zurück."),
    ("Nobody Wants to Be the Dragon", "Niemand will der Drache sein", "Listen to the council and take down four lamps.", "Hör dem Rat zu und nimm vier Lampen ab."),
    ("The Dragon", "Der Drache", "Take your place in the light.", "Nimm deinen Platz im Licht ein."),
    ("The Last Good Evening", "Der letzte gute Abend", "Set your return point at the inn, eat, and sit with your friends.", "Leg im Gasthaus deinen Rückkehrpunkt fest, iss und setz dich zu deinen Freunden."),
    ("The Road to Illyron", "Die Straße nach Illyron", "Meet Jasper and his cart at the North Gate at first light.", "Triff Jasper und seinen Karren im ersten Licht am Nordtor."),
    ("Ambush!", "Hinterhalt!", "Defend the cart through two waves.", "Verteidige den Karren gegen zwei Wellen."),
    ("The Wounded Scout", "Der verwundete Kundschafter", "Heal Tam and hear what he has to say.", "Heile Tam und hör dir an, was er zu sagen hat."),
    ("Beneath the Hill", "Unter dem Hügel", "Cross the barrow and defeat its Warden.", "Durchquere das Hügelgrab und besiege seinen Wächter."),
    ("Four Winters", "Vier Winter", "Stand up, and follow Lyvara to the watchtower above Illyron.", "Steh auf und folge Lyvara zum Wachturm über Illyron."),
]


# Pictures from the quest chain, in story order. Each appears once it is made.
QUEST_MOMENTS = [
    ("QS-09", ("Step 25 · Bitter Remedy: a brew that foams over at Mira's table", "Schritt 25 · Bittere Arznei: ein Trank, der an Miras Tisch überschäumt")),
    ("QS-10", ("Step 26 · The Old Watchtower: the satchel, and a dark wolf on the stair", "Schritt 26 · Der alte Wachturm: die Tasche und ein dunkler Wolf auf der Treppe")),
    ("QS-13", ("Step 32 · The Last Good Evening: the Alpha's fang on the table", "Schritt 32 · Der letzte gute Abend: der Zahn des Alphas auf dem Tisch")),
]


def quest_moments(ctx):
    shots = [(i, ctx.t(*c)) for i, c in QUEST_MOMENTS if ctx.has(i)]
    if not shots:
        return ""
    return (f'<h2 style="margin-top:80px">{ctx.t("Moments along the way", "Momente unterwegs")}</h2>'
            + ctx.gallery(shots, "gallery-3 gallery-169"))


# where each part of the quest chain is played: (first step, place)
QUEST_PLACES = [(1, ("The river road", "Die Straße am Fluss")), (2, ("New in Elmara", "Neu in Elmara")), (8, ("The closed gate", "Das geschlossene Tor")),
                (12, ("One gate, one night", "Ein Tor, eine Nacht")), (15, ("Three again", "Wieder zu dritt")), (22, ("The Wolfwood", "Der Wolfwood")),
                (29, ("What burned your home", "Was euer Zuhause verbrannt hat")), (33, ("The road to Illyron", "Die Straße nach Illyron")),
                (36, ("Beneath the hill, and after", "Unter dem Hügel, und danach"))]


def quest_log(ctx):
    """The quest chain drawn as the game's quest log: a window, the quests by place, a diamond per quest
    (hollow for the optional one) and a box for its objective."""
    t = ctx.t
    starts = dict(QUEST_PLACES)
    groups, cur = [], None
    for k, (en, de, den, dde) in enumerate(QUESTS, 1):
        if k in starts:
            cur = [starts[k], []]; groups.append(cur)
        optional = den.startswith("Optional")
        goal = tuple((g := x.removeprefix("Optional: "))[:1].upper() + g[1:] for x in (den, dde))
        kind = t("Optional quest", "Optionale Quest") if optional else t("Main quest", "Hauptquest")
        cur[1].append(f'<li class="ql-quest{" is-optional" * optional}"><span class="ql-step">{k}</span>'
                      f'<p class="ql-name"><span class="ql-kind">{kind}</span>{T(ctx, (en, de))}</p>'
                      f'<p class="ql-goal">{T(ctx, goal)}</p></li>')
    body = "".join(f'<section class="ql-place"><h3>{T(ctx, place)}</h3><ol>{"".join(items)}</ol></section>' for place, items in groups)
    head = (f'<p class="ql-head"><span>{t("Quest log", "Questlog")}</span>'
            f'<span>{t("37 main quests", "37 Hauptquests")}</span></p>')
    return f'<div class="quest-log">{head}<div class="ql-body">{body}</div></div>'


def quests_page(ctx):
    t = ctx.t
    return section(f"""
<p class="lede" style="margin-bottom:28px">{t("Thirty-seven steps, from a salt cart in the rain to the watchtower above Illyron. The names are working names.",
                     "Siebenunddreißig Schritte, von einem Salzkarren im Regen bis zum Wachturm über Illyron. Die Namen sind Arbeitstitel.")}</p>
{quest_log(ctx)}
{quest_moments(ctx)}
<h2 style="margin-top:80px">{t("On the side", "Nebenbei")}</h2>
{modes(ctx, [
    (("The linden", "Die Linde"), ("The bounty board", "Das Kopfgeldbrett"),
     ("Repeatable jobs pinned under the old linden: five boar, or five Moonberries from the glade.",
      "Wiederholbare Aufträge unter der alten Linde: fünf Wildschweine oder fünf Mondbeeren von der Lichtung.")),
    (("The hunter's blind", "Der Hochsitz"), ("A ranger's hunt", "Eine Rangerjagd"),
     ("A hunt from the raised stand deep in the beech forest.", "Eine Jagd vom Hochsitz tief im Buchenwald."), "SD-02"),
    (("The old glade", "Die alte Lichtung"), ("The stone circle", "Der Steinkreis"),
     ("A ring of standing stones around a single ancient oak, and a story older than the town.",
      "Ein Ring aus stehenden Steinen um eine einzelne uralte Eiche, und eine Geschichte, die älter ist als die Stadt."), "SD-03"),
])}""")


def alpha_page(ctx):
    t = ctx.t
    return section(f"""
<div class="intro" style="margin-bottom:72px">
  <div class="prose">
    {quote(ctx, ("It's bigger than the others. Bigger than any wolf should be. Take antidotes.",
                 "Er ist größer als die anderen. Größer, als ein Wolf sein sollte. Nimm Gegengift mit."), ("Captain Roland", "Hauptmann Roland"))}
    <p>{t("The Alpha leads the pack from a den under a rock outcrop deep in the spruce. It is the first big boss of the vertical slice: winnable alone "
          "at level 8 with any job, and noticeably easier with another player who can hold its attention or keep you healed.",
          "Der Alpha führt das Rudel aus einem Bau unter einem Felsvorsprung tief im Fichtenwald. Er ist der erste große Boss der Vertical Slice: "
          "allein auf Stufe 8 mit jedem Job zu schaffen und spürbar leichter mit einem anderen Spieler, der seine Aufmerksamkeit hält oder dich heilt.")}</p>
  </div>
  {facts(ctx, [
      (("Where", "Wo"), ("The wolf den, deep in the spruce wood", "Der Wolfsbau, tief im Fichtenwald")),
      (("Level", "Stufe"), ("8, elite", "8, Elite")),
      (("Size", "Größe"), ("2.2 m long, 1.1 m at the shoulder", "2,2 m lang, 1,1 m Schulterhöhe")),
      (("Drops", "Beute"), ("Alpha fang, always; a rare item, sometimes", "Alphazahn immer, manchmal ein seltener Gegenstand")),
  ])}
</div>
<h2>{t("Three phases", "Drei Phasen")}</h2>
{modes(ctx, [
    (("100 – 60 %", "100 – 60 %"), ("The hunt", "Die Jagd"),
     ("Bite combos, a Lunge along a line you can see coming, and Rend, a bleed that a healer can cleanse.",
      "Bisskombos, ein Sprung entlang einer Linie, die du kommen siehst, und Zerfleischen, eine Blutung, die ein Heiler reinigen kann."), "ALPHA-1"),
    (("60 – 25 %", "60 – 25 %"), ("The howl", "Das Heulen"),
     ("It howls for two grey wolves and grows stronger. Interrupt the howl, or kill the adds fast.",
      "Er heult nach zwei grauen Wölfen und wird stärker. Unterbrich das Heulen oder töte die Helfer schnell."), "ALPHA-2"),
    (("Below 25 %", "Unter 25 %"), ("Frenzy", "Raserei"),
     ("Faster attacks and Savage Spin, a circle around it marked on the ground. Step out, then finish it.",
      "Schnellere Angriffe und Wilder Wirbel, ein Kreis um ihn, der am Boden markiert ist. Raus aus dem Kreis, dann erledige ihn."), "ALPHA-3"),
])}
<div style="margin-top:72px">
{feature(ctx, "KA-07", ("The arena", "Die Arena"), ("The den", "Der Bau"), [
    ("A clearing of trampled earth and pine needles, ringed by fallen trunks, with the cave mouth at the back. Bones and a torn "
     "traveller's pack near the entrance. One shaft of pale light.",
     "Eine Lichtung aus zertrampelter Erde und Fichtennadeln, umringt von umgestürzten Stämmen, mit dem Höhleneingang im Hintergrund. "
     "Knochen und ein zerrissener Reisesack am Eingang. Ein einzelner Strahl fahlen Lichts.")])}
</div>
{after_alpha(ctx)}
{back(ctx, "journey/index.html", ("Back to the journey", "Zurück zur Reise"))}""")


def after_alpha(ctx):
    if not ctx.has("ALPHA-4"):
        return ""
    return '<div style="margin-top:72px">' + feature(ctx, "ALPHA-4", ("After the fight", "Nach dem Kampf"), ("The den goes quiet", "Im Bau wird es still"), [
        ("When the Alpha falls, the clearing goes still. Catch your breath, let the healer patch you up, and take its fang back to "
         "Elmara: the town will want to hear about it.",
         "Wenn der Alpha fällt, wird es auf der Lichtung still. Komm wieder zu Atem, lass dich vom Heiler verarzten und bring seinen "
         "Zahn nach Elmara: Die Stadt wird davon hören wollen.")], flip=True) + "</div>"


PAGES = {
    "journey/index.html": dict(
        title=("From Portal to Watchtower", "Vom Portal zum Wachturm"), kicker=("The Journey", "Die Reise"),
        lede=("The whole vertical slice, stop by stop.", "Die ganze Vertical Slice, Station für Station."),
        banner=["JOURNEY-BANNER", "KA-03"], body=path_page),
    "journey/quests.html": dict(
        title=("The Quest Chain", "Die Questreihe"), kicker=("The Journey", "Die Reise"),
        lede=("Every step of the main story, and what waits on the side.", "Jeder Schritt der Hauptgeschichte, und was nebenbei wartet."),
        banner=["SD-01", "VW-02"], body=quests_page),
    "journey/the-alpha.html": dict(night=True,
        title=("The Alpha", "Der Alpha"), kicker=("Boss", "Boss"),
        lede=("The wolf that taught the pack to come out of the trees.", "Der Wolf, der dem Rudel beibrachte, aus den Bäumen zu kommen."),
        banner=["ALPHA-2", "KA-07"], body=alpha_page),
}
