"""Home page (English and German)."""
from illustration import hero_svg

WOOD = '<div class="wood" aria-hidden="true"></div>'   # the line of spruces every picture ends in

# The journey, Rune Portal to watchtower. Shared with pages/journey.py so the two never drift apart.
ACTS = [
    (("Act 0", "Akt 0"), ("The last cart", "Der letzte Karren"),
     ("They only want the horse.", "Sie wollen nur das Pferd."), ""),
    (("Act 1", "Akt 1"), ("The Rune Portal", "Das Runenportal"),
     ("The stone hums. The road leads north.", "Der Stein summt. Die Straße führt nach Norden."), ""),
    (("Act 2", "Akt 2"), ("The Watch House", "Das Wachhaus"),
     ("Captain Roland has a task, and not enough people.", "Hauptmann Roland hat eine Aufgabe und zu wenig Leute."), ""),
    (("Act 3", "Akt 3"), ("Choose your path", "Wähle deinen Weg"),
     ("Steel, bow, spring water or flame.", "Stahl, Bogen, Quellwasser oder Flamme."), ""),
    (("Act 4", "Akt 4"), ("The training grounds", "Die Übungsplätze"),
     ("The dummy does not hit back. Yet.", "Die Puppe schlägt nicht zurück. Noch nicht."), ""),
    (("Act 5", "Akt 5"), ("The forest edge", "Der Waldrand"),
     ("Silverleaf grows where the birches thin out.", "Silberblatt wächst dort, wo die Birken lichter werden."), ""),
    (("Act 6", "Akt 6"), ("The closed gate", "Das geschlossene Tor"),
     ("Five children on a cart, and nobody at the reins.", "Fünf Kinder auf einem Karren, und niemand hält die Zügel."), ""),
    (("Act 7", "Akt 7"), ("The night on the wall", "Die Nacht auf der Mauer"),
     ("Four guilds, one wall, twelve lamps.", "Vier Gilden, eine Mauer, zwölf Lampen."), "boss"),
    (("Act 8", "Akt 8"), ("The pack", "Das Rudel"),
     ("Grey shapes between the beeches.", "Graue Schatten zwischen den Buchen."), ""),
    (("Act 9", "Akt 9"), ("Town life", "Stadtleben"),
     ("Pelts for iron, iron for bracers.", "Felle gegen Eisen, Eisen für Armschienen."), ""),
    (("Act 10", "Akt 10"), ("The Alpha", "Der Alpha"),
     ("Bigger than the stories said.", "Größer, als die Geschichten erzählten."), "boss"),
    (("Act 11", "Akt 11"), ("The dragon", "Der Drache"),
     ("Somebody has to count to nine.", "Jemand muss bis neun zählen."), "boss"),
    (("Act 12", "Akt 12"), ("The road to Illyron", "Die Straße nach Illyron"),
     ("One merchant's cart, and one already overturned.", "Ein Händlerkarren, und einer, der schon umgestürzt ist."), ""),
    (("Act 13", "Akt 13"), ("Beneath the hill", "Unter dem Hügel"),
     ("Old stone, and something older behind it.", "Alter Stein, und dahinter etwas noch Älteres."), ""),
    (("Act 14", "Akt 14"), ("The Southbank Watchtower", "Der Wachturm am Südufer"),
     ("Illyron below, and the end of the vertical slice.", "Unten liegt Illyron, und hier endet die Vertical Slice."), "end"),
]

JOBS = [
    ("paladin", "Paladin", ("Tank", "Tank"), ("FULL_PALADIN_M", "PORTRAIT-PALADIN-M"), ("Bron, at the training yard", "Bron, auf dem Übungsplatz"),
     ("Shield up. Again.", "Schild hoch. Nochmal.")),
    ("ranger", "Ranger", ("Ranged damage", "Fernkampf-Schaden"), ("FULL_RANGER_F", "PORTRAIT-RANGER-F"), ("Calder, at the Hunters' Lodge", "Calder, an der Jägerhütte"),
     ("Breathe out, then loose.", "Ausatmen, dann loslassen.")),
    ("whitemage", ("White Mage", "Weißmagier"), ("Healer", "Heiler"), ("FULL_WHITEMAGE_F", "PORTRAIT-WHITEMAGE-F"), ("Mira, at the Spring Shrine", "Mira, am Quellschrein"),
     ("Keep them standing. That is the whole job.", "Halt sie auf den Beinen. Das ist die ganze Arbeit.")),
    ("elementalist", ("Elementalist", "Elementarist"), ("Magic damage", "Magie-Schaden"), ("FULL_ELEMENTALIST_M", "PORTRAIT-ELEMENTALIST-M"), ("Elwyn, in the tower courtyard", "Elwyn, im Turmhof"),
     ("Fire is easy. Stopping is the hard part.", "Feuer ist leicht. Aufhören ist das Schwere.")),
]


def _T(ctx, v):
    return ctx.t(*v) if isinstance(v, (tuple, list)) else v



# ---- New Year 2027: to 6 January 2027 the hero shows the New Year card with falling snow (from 24 December on it was the Christmas picture, XMAS-2026).
# The visitor's own date decides; outside these days, or without JavaScript, the front page stays as it is.
# Remove this block, its CSS (.is-xmas) and the snow in site.js after 6 January 2027.
# Test in the preview with ?season=xmas or ?season=off.
XMAS_ID = "NEWYEAR-2027"


def _xmas(ctx, t):
    if not ctx.has(XMAS_ID):
        return ""
    alt = t("New Year's night on the snowy hill above Elmara: Joren, Evran, Liora and Lyvara stand close together with sparklers, over the "
            "lit town there are fireworks, one of them in the shape of a howling wolf, and the sky says Happy New Year 2027.",
            "Neujahrsnacht auf dem verschneiten Hügel über Elmara: Joren, Evran, Liora und Lyvara stehen mit Wunderkerzen dicht beisammen, "
            "über der hell erleuchteten Stadt steigt Feuerwerk auf, eines davon in Gestalt eines heulenden Wolfs, und am Himmel steht Happy New Year 2027.")
    src = ctx.img_src(XMAS_ID, "full")
    return ("<script>(function(){var q=/[?&]season=(xmas|off)/.exec(location.search),n=new Date(),"
            "d=n.getFullYear()*10000+(n.getMonth()+1)*100+n.getDate(),"
            "on=q?q[1]==='xmas':(d>=20261224&&d<=20270106);if(!on)return;"
            "var i=document.currentScript.previousElementSibling;"
            f'document.documentElement.classList.add("is-xmas");i.src="{src}";i.alt="{alt}";'
            "})()</script>")

def body(ctx):
    u, t = ctx.url, ctx.t

    pillars = [
        (("VL-01", "KA-01"), t("A town that feels lived in", "Eine Stadt, in der gelebt wird"),
         t("Half-timbered houses, chimney smoke and firewood under every eave. Elmara is a real place with real work going on.",
           "Fachwerkhäuser, Kaminrauch und Brennholz unter jedem Dachvorsprung. Elmara ist ein echter Ort, in dem echte Arbeit getan wird.")),
        (("HOME-GUILDS", "VW-04"), t("Four guilds, four jobs", "Vier Gilden, vier Jobs"),
         t("Paladin, Ranger, White Mage and Elementalist. Each guild has its own building, banner, trainer and training ground, and one character can learn them all.",
           "Paladin, Ranger, Weißmagier und Elementarist. Jede Gilde hat ihr eigenes Haus, ihr Banner, ihren Trainer und ihren Übungsplatz, und eine Figur kann sie alle lernen.")),
        (("HOME-FIGHT", "KA-05"), t("Fights you can read", "Kämpfe, die man lesen kann"),
         t("Tab-target combat with a hotbar of abilities. Every special attack shows on the ground before it lands.",
           "Tab-Target-Kampf mit einer Leiste voller Fähigkeiten. Jeder Spezialangriff zeigt sich am Boden, bevor er trifft.")),
        (("HOME-FOREST", "KA-06"), t("A forest that grows older", "Ein Wald, der älter wird"),
         t("The Wolfwood is built in rings. The deeper you go, the darker the trees and the bolder the wolves.",
           "Der Wolfwood ist in Ringen angelegt. Je tiefer du gehst, desto dunkler die Bäume und desto kühner die Wölfe.")),
        (("RD-02", "VW-08"), t("The road goes on", "Die Straße geht weiter"),
         t("Guard a merchant's cart, survive an ambush, clear a dungeon under the hill and reach the Southbank Watchtower above Illyron.",
           "Begleite einen Händlerkarren, überlebe einen Hinterhalt, säubere ein Verlies unter dem Hügel und erreiche den Wachturm am Südufer über Illyron.")),
    ]
    pillar_html = "".join(f'<li class="pillar">{ctx.figure(i, caption=n, alt=n, show_caption=False)}<h3>{n}</h3><p>{d}</p></li>' for i, n, d in pillars)

    job_html = "".join(
        f'<li><a class="job-card job-{key}" href="{u("game/jobs.html")}#{key}">{ctx.figure(img, alt=_T(ctx, name), link=False)}'
        f'<span class="job-body"><span class="job-role">{_T(ctx, role)}</span><span class="job-name">{_T(ctx, name)}</span>'
        f'<span class="job-line">{t("“", "„")}{_T(ctx, line)}{t("”", "“")}</span></span></a></li>'
        for key, name, role, img, where, line in JOBS)

    cast = [
        ("CH-ROLAND", t("Captain Roland", "Hauptmann Roland"), t("The tired border captain", "Der müde Grenzhauptmann")),
        ("CH-HALDOR", "Harlan", t("The smith", "Der Schmied")),
        ("CH-MIRA", "Mira", t("The herbalist", "Die Kräuterkundige")),
        ("CH-ELWYN", "Elwyn", t("The mage in the tower", "Der Magier im Turm")),
        ("CH-JOST", "Joren", t("The friend who jokes", "Der Freund, der Witze macht")),
        ("CH-LYVARA", "Lyvara", t("The healer who finds you", "Die Heilerin, die dich findet")),
        ("CH-CLOTILDE", "Clotilde", t("The innkeeper", "Die Wirtin")),
        ("CH-HAGEN", "Calder", t("The Ranger master", "Der Rangermeister")),
    ]
    # The cards show the wide action shots cut to a tall card; this is where in each shot the person stands
    # (0% = the left edge of the picture, 100% = the right). Measured on the ACT-CH- pictures, 24 Dec 2026.
    focus = {"CH-ROLAND": "44%", "CH-HALDOR": "34%", "CH-MIRA": "30%", "CH-ELWYN": "52%", "CH-JOST": "4%",
             "CH-LYVARA": "6%", "CH-CLOTILDE": "50%", "CH-HAGEN": "20%"}
    cast_html = "".join(
        f'<a class="portrait" style="--fx:{focus.get(i, "50%")}" href="{u("characters/index.html")}">{ctx.figure(i, alt=n, link=False)}'
        f'<span class="portrait-text"><span class="portrait-name">{n}</span><span class="portrait-role">{r}</span></span></a>'
        for i, n, r in cast)

    oq, cq = t("“", "„"), t("”", "“")
    trail_html = "".join(
        f'<li class="waypoint{" wp-" + kind if kind else ""}" style="--i:{k}"><a href="{u("journey/index.html")}#act-{k}">'
        f'<span class="wp-act">{_T(ctx, act)}</span><span class="wp-name">{_T(ctx, name)}</span>'
        f'<span class="wp-line">{oq}{_T(ctx, line)}{cq}</span></a></li>'
        for k, (act, name, line, kind) in enumerate(ACTS))

    facts = [
        (t("Genre", "Genre"), t("Third-person fantasy online MMO", "Fantasy-Online-MMO in der dritten Person")),
        (t("Combat", "Kampf"), t("Tab-target, hotbar, group roles", "Tab-Target, Fähigkeitenleiste, Gruppenrollen")),
        (t("Jobs", "Jobs"), t("Paladin, Ranger, White Mage, Elementalist: switch between them, level each on its own",
                             "Paladin, Ranger, Weißmagier, Elementarist: zwischen ihnen wechseln, jeden für sich leveln")),
        (t("Your character", "Deine Figur"), t("One of eight heroes, four women and four men, chosen in the character creator; different races to choose from later", "Einer von acht Helden, vier Frauen und vier Männer, gewählt im Charakter-Editor; später auch verschiedene Völker zur Auswahl")),
        (t("Players", "Spieler"), t("Many players at the same time, online in one world", "Viele Spieler gleichzeitig, online in einer Welt")),
        (t("Vertical slice", "Vertical Slice"), t("A small finished part of the MMO, not the full game", "Ein kleiner fertiger Teil des MMOs, nicht das ganze Spiel")),
        (t("Look", "Look"), t("Modern anime, painted by hand", "Moderner Anime, von Hand gemalt")),
        (t("Engine", "Engine"), "Unreal Engine 5"),
    ]
    fact_html = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts)

    key = "KEYART"  # the commissioned hero painting only; the drawn stand-in shows until it exists
    hero_cls = "hero"
    if ctx.has(key):
        alt = t("Below the walls of Elmara, a Paladin catches the leaping Alpha on his shield while a White Mage, "
                "an Elementalist and a Ranger hold off the wolf pack coming out of the Wolfwood.",
                "Unter den Mauern von Elmara fängt ein Paladin den springenden Alpha mit seinem Schild ab, während eine "
                "Weißmagierin, ein Elementarist und eine Rangerin das Wolfsrudel aus dem Wolfwood zurückhalten.")
        # The logo is its own transparent layer over the painting's calm sky, so it stays sharp at every size.
        hero_cls = "hero hero-has-art"
        hero_art = (f'<div class="hero-stage"><div class="hero-art"><img class="hero-painting" src="{ctx.img_src(key, "full")}" alt="{alt}" fetchpriority="high">'
                    + _xmas(ctx, t) + ARRIVAL
                    + (f'<h1 class="hero-logo"><img src="{ctx.img_src("TITLE-LOGO", "full")}" alt="Destiny of Valendhar: The Wolf\'s Vigil" fetchpriority="high">'
                       f'<img class="logo-light" src="{ctx.asset("assets/img/site/logo-light.webp")}" alt=""></h1>'
                       if ctx.has("TITLE-LOGO") else
                       '<h1 class="hero-wordmark"><span class="wm-small">Destiny of</span><span class="wm-big">Valendhar</span></h1>')
                    + "</div>" + WOOD + "</div>")
    else:
        alt = t("A traveller at the Rune Portal looks up the road to the gate of Elmara.",
                "Ein Reisender am Runenportal blickt die Straße hinauf zum Tor von Elmara.")
        hero_art = (f'<div class="hero-art">{hero_svg(alt)}'
                    '<h1 class="hero-wordmark"><span class="wm-small">Destiny of</span><span class="wm-big">Valendhar</span></h1></div>')

    pic = ctx.pick("DAY-EVENING", "VL-02", "KA-03")
    scene = (f'<img src="{ctx.img_src(pic, "full")}" alt="{t("The main street of Elmara in the evening light", "Die Hauptgasse von Elmara im Abendlicht")}" loading="lazy" decoding="async">'
             if ctx.has(pic) else "")

    return f"""
<section class="{hero_cls}">
  {hero_art}
  <div class="wrap hero-panel">
    <div class="hero-copy">
      <p class="hero-hook">{t("Three friends want to know who burned their village. One of them is you.",
                              "Drei Freunde wollen wissen, wer ihr Dorf verbrannt hat. Einer davon bist du.")}</p>
      <p class="hero-sub">{t("Destiny of Valendhar is a fantasy online MMO, played by many players at the same time, with tab-target combat and four job guilds. "
                             "This site shows its vertical slice, not the full game: from the border town of Elmara through the Wolfwood to the Southbank Watchtower above Illyron.",
                             "Destiny of Valendhar ist ein Fantasy-Online-MMO, das viele Spieler gleichzeitig spielen, mit Tab-Target-Kampf und vier Job-Gilden. "
                             "Diese Seite zeigt seine Vertical Slice, nicht das ganze Spiel: von der Grenzstadt Elmara durch den Wolfwood bis zum Wachturm am Südufer über Illyron.")}</p>
      <div class="cta-row">
        <a class="btn btn-gold" href="{u('journey/index.html')}">{t("Walk the journey", "Die Reise antreten")}</a>
        <a class="btn btn-ghost" href="{u('game/jobs.html')}">{t("Meet the four jobs", "Die vier Jobs ansehen")}</a>
      </div>
    </div>
  </div>
</section>

<section class="wrap section intro">
  <div class="intro-text">
    <h2 class="intro-title">{t("Every blade, bow and spell is needed", "Jede Klinge, jeder Bogen und jeder Zauber wird gebraucht")}</h2>
    <p class="big">{t("Four years ago you were sent away. Now you come home on foot to Elmara, a walled border town at the edge of the Wolfwood, "
                      "to become an adventurer. The two friends you came back for left yesterday.",
                      "Vor vier Jahren hat man dich fortgeschickt. Jetzt kommst du zu Fuß nach Hause, nach Elmara, einer ummauerten Grenzstadt am Rand des "
                      "Wolfwoods, um Abenteurer zu werden. Die zwei Freunde, wegen denen du zurück bist, sind gestern aufgebrochen.")}</p>
    <p>{t("Captain Roland is short of people and the wolves have started coming out of the trees. You choose your first job at one of four guilds, "
          "learn to fight and gather, thin out the wolves, gear up at the forge and finally face the Alpha in its den. By then "
          "you are three again, and the road to Illyron opens: a cart to protect, an ambush to survive, and a hill with an old tomb inside.",
          "Hauptmann Roland fehlen Leute, und die Wölfe kommen neuerdings aus dem Wald. Du wählst deinen ersten Job in einer von vier Gilden, lernst "
          "zu kämpfen und zu sammeln, dünnst die Wölfe aus, rüstest dich in der Schmiede aus und stellst dich schließlich dem Alpha in "
          "seinem Bau. Da seid ihr längst wieder zu dritt, und die Straße nach Illyron liegt vor euch: ein Karren, den ihr beschützen müsst, ein "
          "Hinterhalt, den ihr überleben müsst, und ein Hügel mit einem alten Grab darin.")}</p>
    <a class="text-link" href="{u('world/story.html')}">{t("Read the story", "Zur Geschichte")}</a><br>
    <a class="text-link" href="{u('game/index.html')}">{t("Read the full overview", "Zum vollständigen Überblick")}</a>
  </div>
  <dl class="facts">{fact_html}</dl>
</section>

<section class="wrap section">
  <div class="section-head">
    <h2>{t("Four guilds, one town", "Vier Gilden, eine Stadt")}</h2>
    <a class="text-link" href="{u('game/jobs.html')}">{t("All four jobs and their abilities", "Alle vier Jobs und ihre Fähigkeiten")}</a>
  </div>
  <ul class="jobs">{job_html}</ul>
</section>

<section class="palisade">
  <div class="wrap section">
    <h2>{t("What shapes the adventure", "Was das Abenteuer ausmacht")}</h2>
    <ul class="pillars">{pillar_html}</ul>
  </div>
</section>

<section class="scene">
  <div class="scene-pic">{scene}{WOOD}</div>
  <div class="wrap scene-text">
      <h2>{t("Elmara guards the road", "Elmara bewacht die Straße")}</h2>
    <div class="scene-body">
    <p>{t("Behind an oval stone wall stand steep-roofed half-timbered houses, a market square with a sandstone fountain, "
          "a forge, an inn called the Wolf's Rest and a town hall with a slate bell turret. The town lives on timber, and it "
          "keeps watch over the road to Illyron, the big city on the river Verrin.",
          "Hinter einer ovalen Steinmauer stehen steilgiebelige Fachwerkhäuser, ein Marktplatz mit einem "
          "Sandsteinbrunnen, eine Schmiede, ein Gasthaus namens Zur Wolfsrast und ein Rathaus mit einem schiefergedeckten "
          "Glockentürmchen. Die Stadt lebt vom Holz und wacht über die Straße nach Illyron, der großen Stadt am Fluss Verrin.")}</p>
    <p>{t("North and west the Wolfwood begins: birch and hazel at the edge, tall beeches and old oaks further in, and dark spruce "
          "where the wolf den is.",
          "Im Norden und Westen beginnt der Wolfwood: Birken und Haselsträucher am Rand, hohe Buchen und alte Eichen weiter drinnen "
          "und dunkle Fichten dort, wo der Wolfsbau liegt.")}</p>
    <a class="text-link" href="{u('world/elmara.html')}">{t("Walk through Elmara", "Durch Elmara gehen")}</a>
    </div>
  </div>
</section>

<section class="cast-band">
  <div class="wrap section">
    <div class="section-head">
      <h2>{t("Who you'll meet", "Wen du triffst")}</h2>
      <a class="text-link" href="{u('characters/index.html')}">{t("All the people of Elmara", "Alle Leute von Elmara")}</a>
    </div>
    <div class="cast">{cast_html}</div>
  </div>
</section>

<section class="trail-band">
  <div class="wrap section">
    <div class="trail-head">
      <div>
        
        <h2>{t("From the Rune Portal to the Southbank Watchtower", "Vom Runenportal bis zum Wachturm am Südufer")}</h2>
        <p>{t("Fifteen stops on one road. Each one teaches something new, from the first step to a boss fight and a dungeon.",
              "Fünfzehn Stationen auf einer Straße. Jede bringt dir etwas Neues bei, vom ersten Schritt bis zum Bosskampf und zum Verlies.")}</p>
      </div>
      {ctx.figure("TD-04", alt=t("Painted map of the Wolfwood", "Gemalte Karte des Wolfwoods"))}
    </div>
    <div class="trail-way"><span class="trail-lit" aria-hidden="true"></span><ol class="trail">{trail_html}</ol></div>
  </div>
</section>

<section class="story-band">
  <div class="wrap section story-inner">
    <h2>{t("A notice in the Watch House", "Ein Aushang im Wachhaus")}</h2>
    <p class="story-note">{t("Pinned beside the map of the region", "Neben der Karte der Gegend angeheftet")}</p>
    <p class="story-quote">{oq}{t("Three sheep at the mill, a woodcutter's dog, and now tracks inside the north pasture. The pack "
                              "has never come this close. Anyone who can hold a weapon, report to me.",
                              "Drei Schafe an der Mühle, der Hund eines Holzfällers, und jetzt Spuren auf der Nordweide. So nah "
                              "war das Rudel noch nie. Wer eine Waffe halten kann, meldet sich bei mir.")}{cq}<br>
      <em>{t("Captain Roland", "Hauptmann Roland")}</em></p>
    <a class="btn btn-ghost" href="{u('journey/quests.html')}">{t("See the quest chain", "Zur Questreihe")}</a>
  </div>
</section>
"""


# The one moment on arrival: the key art comes up out of the night and a few amber motes rise, once per visit.
# The script marks a visit already greeted, so a return to the front page in the same visit stays still.
ARRIVAL = ('<script>try{if(sessionStorage.getItem("vd-arrived"))document.documentElement.classList.add("arrived");'
           'else sessionStorage.setItem("vd-arrived","1")}catch(e){}</script>'
           '<div class="hero-motes" aria-hidden="true"><i style="--x:34%;--d:0.99s;--t:5.0s;--s:5.3px;--w:3px"></i><i style="--x:38%;--d:0.81s;--t:4.7s;--s:5.0px;--w:-5px"></i><i style="--x:12%;--d:0.87s;--t:4.5s;--s:10.1px;--w:-30px"></i><i style="--x:26%;--d:1.89s;--t:5.7s;--s:8.5px;--w:-8px"></i><i style="--x:92%;--d:0.79s;--t:5.5s;--s:6.7px;--w:-28px"></i><i style="--x:16%;--d:1.29s;--t:5.4s;--s:5.9px;--w:7px"></i><i style="--x:62%;--d:1.41s;--t:4.8s;--s:5.3px;--w:-35px"></i><i style="--x:24%;--d:1.99s;--t:4.5s;--s:6.9px;--w:7px"></i><i style="--x:46%;--d:1.27s;--t:5.3s;--s:9.3px;--w:-20px"></i><i style="--x:57%;--d:1.70s;--t:5.5s;--s:9.4px;--w:-17px"></i><i style="--x:92%;--d:0.92s;--t:4.5s;--s:9.6px;--w:-28px"></i><i style="--x:49%;--d:0.77s;--t:5.1s;--s:9.8px;--w:6px"></i><i style="--x:83%;--d:1.30s;--t:5.1s;--s:8.6px;--w:6px"></i><i style="--x:46%;--d:2.30s;--t:5.7s;--s:7.8px;--w:13px"></i><i style="--x:11%;--d:2.03s;--t:5.0s;--s:11.2px;--w:26px"></i><i style="--x:31%;--d:1.43s;--t:5.1s;--s:5.0px;--w:-3px"></i></div>')


PAGES = {
    "index.html": dict(
        title=("Home", "Start"),
        description=("Destiny of Valendhar: a fantasy online MMO. This site shows its vertical slice, which runs from the border town of Elmara "
                     "through the Wolfwood to the Southbank Watchtower above Illyron.",
                     "Destiny of Valendhar: ein Fantasy-Online-MMO. Diese Seite zeigt seine Vertical Slice, die von der Grenzstadt Elmara "
                     "durch den Wolfwood bis zum Wachturm am Südufer über Illyron führt."),
        body=body,
        custom_header=True,
        og=["KEYART-SHARE", "KEYART", "KA-03"],
    )
}
