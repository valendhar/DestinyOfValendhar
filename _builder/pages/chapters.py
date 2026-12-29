"""The big pieces of the story, one page each: the opening (The Last Cart), the refugees and the night on the wall, and the dragon.
Facts from _Docs/Story/Compiled/60, 62 (opening), 30 (gate and wall), 89 and _Docs/18 (dragon). Some story secrets are left out on purpose, see _Docs/held_for_release.txt (29 Dec 2026)."""
from components import T, facts, feature, loops, modes, paras, quote, section

GAP = "margin:-32px 0 88px"


def pics(ctx, items, cls="gallery-2 gallery-169", style=GAP):
    return f'<div style="{style}">{ctx.gallery([(i, ctx.t(*c)) for i, c in items], cls)}</div>'


def next_link(ctx, path, label):
    return f'<p class="back"><a class="text-link" href="{ctx.url(path)}">{T(ctx, label)}</a></p>'


# ---------------------------------------------------------------- the opening
def last_cart(ctx):
    t = ctx.t
    return section(f"""
<div class="intro" style="margin-bottom:80px">
  <div class="prose">
    <p class="big">{t("You have been on the road for nine days, and it has rained on seven of them. The carter has one question left, and he has been saving it up.",
                      "Seit neun Tagen bist du unterwegs, und an sieben davon hat es geregnet. Der Kutscher hat noch eine Frage übrig, und die hat er sich aufgehoben.")}</p>
    <p>{t("His name is Crake. He is a thin man of about sixty with a very wide hat, and he is driving the last cart of the season, with salt in it. "
          "Other carters ask for money. Crake asks questions. You have a letter in your shirt that says you are not to talk about where you were born, "
          "so you have told him that it was on a farm. You told him that on Monday, too.",
          "Er heißt Crake, ein dünner Mann um die sechzig mit einem sehr breiten Hut, und er fährt den letzten Karren des Jahres, mit Salz darauf. "
          "Andere Kutscher verlangen Geld. Crake stellt Fragen. In deinem Hemd steckt ein Brief, in dem steht, dass du nicht darüber reden sollst, wo du "
          "geboren bist. Also hast du ihm gesagt, es sei auf einem Hof gewesen. Das hast du ihm am Montag auch schon gesagt.")}</p>
  </div>
  {facts(ctx, [
      (("Where", "Wo"), ("The river road, six days from Elmara", "Die Straße am Fluss, sechs Tage vor Elmara")),
      (("When", "Wann"), ("Autumn 1769, in the rain", "Herbst 1769, im Regen")),
      (("At your side", "An deiner Seite"), ("Crake, and a brown mare called Duchess", "Crake und eine braune Stute namens Duchess")),
      (("Your weapon", "Deine Waffe"), ("The pole that holds up the cart", "Die Stange, die sonst den Karren stützt")),
      (("First boss", "Erster Boss"), ("A foreman with a sledgehammer", "Eine Vorarbeiterin mit einem Vorschlaghammer")),
  ])}
</div>
{feature(ctx, "ACT-CART-ARROW", ("On the river road", "Auf der Straße am Fluss"), ("An arrow in the salt", "Ein Pfeil im Salz"), [
    ("The question never gets an answer. Something strikes the sack between you, and you both look down at it. In thirty years nobody has ever shot at "
     "Crake, and he would have liked a moment to get used to it. Duchess doesn't need one. She goes sideways, one wheel goes over the edge, and then "
     "everything slides at once: the sacks, the lantern, the carter and you.",
     "Auf die Frage kommt nie eine Antwort. Etwas schlägt in den Sack zwischen euch, und ihr seht beide hinunter. In dreißig Jahren hat noch nie jemand auf "
     "Crake geschossen, und er hätte gern einen Moment gehabt, um sich daran zu gewöhnen. Duchess braucht keinen. Sie springt zur Seite, ein Rad rutscht "
     "über die Kante, und dann kommt alles auf einmal ins Rutschen: die Säcke, die Laterne, der Kutscher und du."),
    ("Down the road comes a man with a long knife. He isn't hurrying. They only want the horse, he says. You have never hit anybody in your life, but "
     "under the box lies a good piece of ash, longer than a man.",
     "Die Straße herunter kommt ein Mann mit einem langen Messer. Er hat es nicht eilig. Sie wollen nur das Pferd, sagt er. Du hast noch nie im Leben "
     "jemanden geschlagen, aber unter dem Kutschbock liegt eine gute Stange aus Eschenholz, länger als ein Mann.")])}
{pics(ctx, [
    ("ACT-CART-FALL", ("One wheel over the edge, and the river much too near", "Ein Rad über der Kante, und der Fluss ist viel zu nah")),
    ("ACT-CART-FORD", ("At the ford, where there isn't a ford any more", "An der Furt, die keine Furt mehr ist")),
])}
<h2 style="margin-top:72px">{t("How to fight, according to a carter", "Kämpfen lernen, von einem Kutscher")}</h2>
<p class="lede" style="margin-bottom:28px">{t("Crake throws salt and gives advice. Both turn out to be useful, and they are the first lessons of the game.",
    "Crake wirft mit Salz und mit guten Ratschlägen. Beides erweist sich als nützlich, und es sind die ersten Lektionen des Spiels.")}</p>
{modes(ctx, [
    (("On the road", "Auf der Straße"), ("“Pick one and stay with him!”", "„Such dir einen aus und bleib bei ihm!“"),
     ("Choose a target, get close enough and swing. It's the same as with geese, says Crake.",
      "Wähl ein Ziel, geh nah genug heran und schlag zu. Das ist wie mit Gänsen, sagt Crake."), "ACT-CART-BLOW"),
    (("On the hill", "Am Hügel"), ("“They shoot at where you are!”", "„Die schießen dahin, wo du bist!“"),
     ("So don't be there. A mark on the ground shows where the arrow will land, and two good steps are enough.",
      "Also sei nicht dort. Eine Markierung am Boden zeigt, wo der Pfeil einschlägt, und zwei gute Schritte genügen."), "ACT-CART-CLIMB"),
    (("At the stones", "Bei den Steinen"), ("Wait for the hammer", "Warte auf den Hammer"),
     ("Every time it strikes, you have two breaths before it goes up again. Use them.",
      "Nach jedem Schlag hast du zwei Atemzüge, bis er wieder hochgeht. Nutze sie."), "ACT-CART-HAMMER"),
])}
<div style="margin-top:88px">
{feature(ctx, "ACT-CART-SITE", ("On top of the hill", "Oben auf dem Hügel"), ("“No visitors, it's a building site”", "„Kein Zutritt, das ist eine Baustelle“"), [
    ("The ford is gone and there are torches on the road, so you climb to the old stones. Somebody is there already. Foreman Sedge has built two bridges "
     "and a very decent granary, and now she is digging up what lies under the ring. It is the colour of honey, and she is paid by weight. She doesn't know "
     "who buys it, and she has made it clear that she doesn't wish to be told.",
     "Die Furt ist weg, und auf der Straße sind Fackeln, also steigt ihr zu den alten Steinen hinauf. Dort ist schon jemand. Vorarbeiterin Sedge hat zwei "
     "Brücken gebaut und einen sehr ordentlichen Kornspeicher, und jetzt gräbt sie aus, was unter dem Steinkreis liegt. Es hat die Farbe von Honig, und "
     "bezahlt wird nach Gewicht. Wer es kauft, weiß sie nicht, und sie hat deutlich gesagt, dass sie es auch nicht wissen will."),
    ("What she needs is a horse. She looks at you, standing in front of the mare with a cart pole, and she sighs, and she reaches for the sledgehammer.",
     "Was ihr fehlt, ist ein Pferd. Sie sieht dich an, wie du mit der Stange vor der Stute stehst, und seufzt, und greift nach dem Vorschlaghammer.")], flip=True)}
{feature(ctx, "ACT-CART-AMBER", ("The Rune Portal", "Das Runenportal"), ("Twelve pieces of amber", "Zwölf Stücke Bernstein"), [
    ("The fight tears the sack on her belt, and twelve lumps of amber roll over the granite. Each one goes grey, and under each one a sign begins to burn "
     "blue. When the ring is closed, the great stone in the middle sighs like a heavy sleeper and gets up. Beneath it the rain stops, and on the wet floor "
     "lies a patch of evening sun that doesn't come from anywhere.",
     "Im Kampf reißt der Beutel an ihrem Gürtel, und zwölf Stücke Bernstein rollen über den Granit. Eines nach dem anderen wird grau, und unter jedem beginnt "
     "ein Zeichen blau zu brennen. Als der Ring geschlossen ist, seufzt der große Stein in der Mitte wie jemand, der tief geschlafen hat, und erhebt sich. "
     "Unter ihm hört der Regen auf, und auf dem nassen Boden liegt ein Fleck Abendsonne, der von nirgendwo kommt."),
    ("It is about as wide as the door of a house. A horse won't fit. The torches are coming over the hill, and it is three steps to Elmara.",
     "Er ist etwa so breit wie eine Haustür. Ein Pferd passt nicht hindurch. Über den Hügel kommen die Fackeln, und bis Elmara sind es drei Schritte.")])}
{pics(ctx, [
    ("ACT-CART-WORD", ("Before you go, Crake gets an answer after all", "Bevor du gehst, bekommt Crake doch noch eine Antwort")),
    ("ACT-CART-STEPS", ("Three steps", "Drei Schritte")),
    ("ACT-CART-ARRIVAL", ("On the other side it hasn't rained since the harvest", "Auf der anderen Seite hat es seit der Ernte nicht geregnet")),
    ("ACT-CART-LETTER", ("“The road is dry until the first frost,” says the letter", "„Bis zum ersten Frost ist die Straße trocken“, steht im Brief")),
])}
</div>
{next_link(ctx, "journey/the-closed-gate.html", ("Go on to One Gate, One Night", "Weiter zu Ein Tor, eine Nacht"))}""")


# ---------------------------------------------------------------- the refugees and the night on the wall
def closed_gate(ctx):
    t = ctx.t
    return section(f"""
<div class="intro" style="margin-bottom:80px">
  <div class="prose">
    <p class="big">{t("You have been in Elmara for a week, and you are only looking for a carter who is a day late.",
                      "Du bist seit einer Woche in Elmara und suchst nur einen Kutscher, der einen Tag zu spät dran ist.")}</p>
    <p>{t("What you find on the east road will close the gate of the town, set four guild masters against each other, and put you on the wall at night "
          "with a weapon you have owned for seven days.",
          "Was du auf der Oststraße findest, wird das Stadttor schließen, vier Gildenmeister gegeneinander aufbringen und dich nachts auf die Mauer stellen, "
          "mit einer Waffe, die du seit sieben Tagen besitzt.")}</p>
  </div>
  {facts(ctx, [
      (("Outside", "Draußen"), ("204 people from the border villages", "204 Menschen aus den Grenzdörfern")),
      (("Inside", "Drinnen"), ("A town of 600, and four opinions", "Eine Stadt mit 600 Einwohnern und vier Meinungen")),
      (("On the wall", "Auf der Mauer"), ("Twelve lamps that keep the dark out", "Zwölf Lampen, die das Dunkel fernhalten")),
      (("Against you", "Gegen euch"), ("Forty raiders with ladders", "Vierzig Räuber mit Leitern")),
      (("Players", "Spieler"), ("1 to 4; friends from the guilds fill the empty places", "1 bis 4, Freunde aus den Gilden füllen freie Plätze")),
  ])}
</div>
{feature(ctx, "STORY-S03", ("The east road", "Die Oststraße"), ("The cart without a driver", "Der Karren ohne Kutscher"), [
    ("A cart stands in the fog. The horse is still harnessed, and nobody is on the box. Under the canvas sit five children, packed between bundles, and the "
     "biggest of them holds a frying pan like a sword. Goodman Farrow got down to push the next cart, she says, and the horse didn't wait. It knew the way.",
     "Im Nebel steht ein Karren. Das Pferd ist noch angespannt, und auf dem Kutschbock sitzt niemand. Unter der Plane hocken fünf Kinder zwischen Bündeln, "
     "und das größte hält eine Bratpfanne wie ein Schwert. Der alte Farrow sei abgestiegen, um den nächsten Karren anzuschieben, sagt das Mädchen, und das Pferd "
     "habe nicht gewartet. Es kannte den Weg."),
    ("Then the fog lifts, and over the hill come the others. A cart, and another cart, and a woman with a door on her back, because it was a good door. "
     "Captain Roland reins in beside you and begins to count them. You can see him stop.",
     "Dann hebt sich der Nebel, und über den Hügel kommen die anderen. Ein Karren, noch ein Karren, eine Frau mit einer Tür auf dem Rücken, weil es eine "
     "gute Tür war. Hauptmann Roland hält neben dir und fängt an, sie zu zählen. Du siehst, wie er damit aufhört.")])}
<div class="gate-talk">
<div>{quote(ctx, ("“The gate is being repaired.” That's what they said in Thornby. And in Marrowfield. Very well repaired gates, they have in this country.",
              "„Das Tor wird gerade repariert.“ Das haben sie in Thornby gesagt. Und in Marrowfield. Sehr gut reparierte Tore haben sie in diesem Land."), ("Old Wick, from the meadow", "Der alte Wick, von der Wiese"))}</div>
<div class="feature-text"><h3>{t("The gate stays shut", "Das Tor bleibt zu")}</h3>{paras(ctx, [
    ("The four guild masters of Elmara sit above the arch and shout. One wants to open. One wants to "
     "know who is behind these people. One needs a tent and water, and one has never asked the lamps to protect so many. The Mayor thanks them for four "
     "excellent points.",
     "Die vier Gildenmeister von Elmara sitzen über dem Torbogen und schreien sich an. Einer "
     "will öffnen. Einer will wissen, wer hinter diesen Leuten her ist. Eine braucht ein Zelt und Wasser, und einer hat die Lampen noch nie gebeten, so viele "
     "zu schützen. Der Bürgermeister dankt ihnen für vier ausgezeichnete Argumente."),
    ("Below, somebody knocks on the gate, politely, again and again. You haven't quarrelled with anybody yet, so you carry the messages.",
     "Unten klopft jemand ans Tor, höflich und immer wieder. Du hast dich noch mit niemandem zerstritten, also trägst du die Nachrichten.")])}</div>
</div>
<h2 style="margin-top:72px">{t("Four guilds go out, and each one brings something back", "Vier Gilden gehen hinaus, und jede bringt etwas mit")}</h2>
<p class="lede" style="margin-bottom:28px">{t("You play the task of your own guild. Not one of the four things means much alone.", "Du spielst den Auftrag deiner eigenen Gilde. Allein bedeutet keines der vier Dinge viel.")}</p>
<div class="modes-4">{modes(ctx, [
    (("Paladin", "Paladin"), ("A cut spoke", "Eine zersägte Speiche"), ("Somebody breaks the wheels of the carts. They don't steal anything. They left a ham.",
      "Jemand macht die Räder der Karren kaputt. Gestohlen wird nichts. Sogar ein Schinken blieb liegen.")),
    (("Ranger", "Ranger"), ("Three candle ends", "Drei Kerzenstummel"), ("Three campfires, and forty men who could have caught up a week ago.",
      "Drei Lagerfeuer und vierzig Männer, die die Leute schon vor einer Woche hätten einholen können.")),
    (("White Mage", "Weißmagier"), ("A black leaf", "Ein schwarzes Blatt"), ("It isn't a fever. Something was put into every well on the road, except the one in Elmara.",
      "Es ist kein Fieber. In jeden Brunnen am Weg hat jemand etwas getan, nur nicht in den von Elmara.")),
    (("Elementalist", "Elementarist"), ("A page of marks", "Eine Seite voller Striche"), ("There are scratches on the outside of the wall, below all twelve lamps. They are ladder heights.",
      "Außen an der Mauer sind Kratzer, unter allen zwölf Lampen. Es sind Leiterhöhen.")),
])}</div>
<div style="margin-top:88px">
{feature(ctx, "STORY-S06", ("Noon", "Mittag"), ("The gate opens by daylight", "Das Tor öffnet sich bei Tageslicht"), [
    ("On one table the four things make a picture. Nobody is chasing these people. Somebody is driving them, like sheep, to this gate, and is waiting for a kind "
     "fool to open it in the middle of the night. So Elmara opens it at noon, in good order, with soup.",
     "Auf einem Tisch ergeben die vier Dinge ein Bild. Niemand verfolgt diese Leute. Jemand treibt sie wie Schafe auf dieses Tor zu und wartet darauf, dass "
     "ein gutherziger Narr es mitten in der Nacht öffnet. Also öffnet Elmara es am Mittag, in aller Ordnung und mit Suppe."),
    ("The Mayor has written a speech. A child coughs outside, and he looks at his paper, folds it up quite small, and says: “Open it.” Whoever is "
     "watching from the hill has seen it too. They will have to come tonight.",
     "Der Bürgermeister hat eine Rede geschrieben. Draußen hustet ein Kind, und er sieht auf sein Blatt, faltet es ganz klein zusammen und sagt: „Macht "
     "auf.“ Wer vom Hügel aus zusieht, hat es auch gesehen. Sie müssen heute Nacht kommen.")])}
{feature(ctx, "STORY-S07", ("That night", "In dieser Nacht"), ("The night on the wall", "Die Nacht auf der Mauer"), [
    ("Bron has the road, Calder has the roofs, Mira has the hall and hopes to be bored, and Elwyn has the lamps. You go where it breaks. It is the first time in "
     "years that four guilds have stood on one wall, and a woman from the meadow takes her place among them with a pitchfork.",
     "Bron hat die Straße, Calder die Dächer, Mira die Halle und hofft auf einen langweiligen Abend, und Elwyn hat die Lampen. Du gehst dahin, wo es "
     "bricht. Zum ersten Mal seit Jahren stehen vier Gilden auf einer Mauer, und eine Frau von der Wiese stellt sich mit einer Mistgabel dazu."),
    ("The raiders run past the grain store and past the treasury. They don't want either of them.",
     "Die Räuber laufen am Kornspeicher vorbei und an der Schatzkammer. Weder das eine noch das andere wollen sie haben.")], flip=True)}
</div>
<div style="margin-top:56px">{loops(ctx, [
    (("The road", "Die Straße"), ("Hold the line of shields before the gate, until they give up the road and run for the wall.", "Haltet die Reihe der Schilde vor dem Tor, bis sie die Straße aufgeben und zur Mauer laufen.")),
    (("The wall-walk", "Der Wehrgang"), ("Throw back the ladders. They fit exactly, because somebody has measured.", "Werft die Leitern zurück. Sie passen genau, denn jemand hat nachgemessen.")),
    (("The south lamp", "Die Südlampe"), ("Captain Rusk has one hand on the lamp already. Defeat him, and don't let him take it.", "Hauptmann Rusk hat schon eine Hand an der Lampe. Besiegt ihn, und lasst sie ihn nicht mitnehmen.")),
], "loops-3")}</div>
<div class="prose" style="margin-top:72px;max-width:68ch">
{quote(ctx, ("Evening! Nothing personal. I'm paid by the lamp.", "’n Abend! Nichts Persönliches. Ich werde pro Lampe bezahlt."), ("Captain Rusk", "Hauptmann Rusk"))}
<p>{t("In the morning there are forty-one wounded and no dead. The registrar counts it three times and then once more, because she likes it. At the gatepost the "
      "four masters cut their marks into the wood side by side, and then somebody holds out the knife to you.",
      "Am Morgen gibt es einundvierzig Verwundete und keinen Toten. Die Schreiberin zählt es dreimal nach und dann noch einmal, weil es ihr gefällt. Am "
      "Torpfosten ritzen die vier Meister ihre Zeichen nebeneinander ins Holz, und dann hält dir jemand das Messer hin.")}</p>
</div>
{next_link(ctx, "journey/the-alpha.html", ("Go on to the Alpha", "Weiter zum Alpha"))}""")


# ---------------------------------------------------------------- the dragon
def nine_game(ctx):
    """The children's game "Dragon", to play on the page: four chalk lamps, a count to nine, one lamp less each round. site.js runs it;
    without JavaScript the block stays hidden and the rules above it say it all."""
    t = ctx.t
    names = [t("top left", "oben links"), t("top right", "oben rechts"), t("bottom left", "unten links"), t("bottom right", "unten rechts")]
    lamps = "".join(f'<button type="button" class="nine-lamp" data-k="{k}" aria-label="{t("Lamp", "Lampe")} {n}"><svg viewBox="0 0 100 100" aria-hidden="true">'
                    '<path d="M50 6C75 5 95 25 94 51 93 77 74 95 49 94 24 93 5 74 6 49 7 25 26 7 53 7"/></svg></button>' for k, n in enumerate(names))
    say = dict(ready=t("Click a lamp to step into it.", "Klick auf eine Lampe, um hineinzugehen."), out=t("Your lamp is out. Run!", "Deine Lampe ist aus. Lauf!"),
               safe=t("Safe. One lamp less now.", "Geschafft. Jetzt ist es eine Lampe weniger."),
               lost=t("Nine! You weren't in a lamp. Nearly doesn't count.", "Neun! Du warst in keiner Lampe. Fast zählt nicht."),
               won=t("The last lamp, and you are standing in it. The other children will never admit it.", "Die letzte Lampe, und du stehst darin. Die anderen Kinder werden es nie zugeben."),
               again=t("Play again", "Noch einmal"))
    data = " ".join(f'data-{k}="{v}"' for k, v in say.items())
    return f"""<div class="nine" hidden {data}>
  <div class="nine-field"><svg class="nine-wings" viewBox="0 0 400 200" aria-hidden="true"><path d="M170 96C140 52 92 34 34 42 58 58 66 74 64 98 84 86 100 90 110 110 124 96 142 98 152 118M230 97C258 50 310 35 367 44 341 60 335 75 337 99 316 88 300 91 291 111 276 97 259 99 248 119M186 66C180 50 178 42 182 30M214 67C221 50 222 41 217 31"/></svg>
    <span class="nine-count" aria-hidden="true"></span>{lamps}<span class="nine-you" aria-hidden="true"></span></div>
  <div class="nine-bar"><p class="nine-say" role="status">{say["ready"]}</p><button type="button" class="btn btn-gold nine-go">{t("Start counting", "Fang an zu zählen")}</button></div>
</div>"""


def dragon(ctx):
    t = ctx.t
    return section(f"""
<div class="intro" style="margin-bottom:72px">
  <div class="prose">
    {quote(ctx, ("It counts to nine, and you stand in a lamp. It rubs one out, and you run to the next. Have none of you been children?",
                 "Er zählt bis neun, und ihr steht in einer Lampe. Er wischt eine weg, und ihr lauft zur nächsten. Ist denn von euch keiner ein Kind gewesen?"),
           ("Grandmother Adelaide", "Großmutter Adelaide"))}
    <p>{t("The wolves were running from something. The Alpha was, too. It is still in the wood, it is hungry, and the lamp at the North Gate won't hold it back "
          "for many more nights. At Oldmere everybody was asleep when it came. In Elmara nobody will be. The town chooses the night itself, hangs four of its own lamps "
          "in the field, and calls it.",
          "Die Wölfe sind vor etwas weggelaufen, und der Alpha auch. Es ist noch im Wald, es hat Hunger, und die Lampe am Nordtor hält es nicht mehr viele Nächte ab. "
          "In Oldmere haben alle geschlafen, als es kam. In Elmara schläft niemand. Die Stadt sucht sich die Nacht selbst aus, hängt vier ihrer eigenen Lampen "
          "aufs Feld und ruft es.")}</p>
  </div>
  {facts(ctx, [
      (("Where", "Wo"), ("The field before the North Gate, at night", "Das Feld vor dem Nordtor, bei Nacht")),
      (("Level", "Stufe"), ("8, a trial for 1 to 4 players", "8, eine Prüfung für 1 bis 4 Spieler")),
      (("At your side", "An deiner Seite"), ("Joren, Liora and a healer", "Joren, Liora und eine Heilerin")),
      (("Safe ground", "Sicherer Boden"), ("The light of a lamp. No fire comes into it", "Das Licht einer Lampe. Kein Feuer kommt hinein")),
      (("Behind you", "Hinter dir"), ("A whole town on the wall, counting aloud", "Eine ganze Stadt auf der Mauer, die laut mitzählt")),
  ])}
</div>
<h2>{t("The game every child in Elmara knows", "Das Spiel, das jedes Kind in Elmara kennt")}</h2>
<p class="lede" style="margin-bottom:28px">{t("The dragon shuts its eyes and counts to nine. At nine you have to stand in a lamp, and each time one more lamp goes out. Nobody has ever asked who invented it.",
    "Der Drache macht die Augen zu und zählt bis neun. Bei neun musst du in einer Lampe stehen, und jedes Mal geht eine Lampe mehr aus. Wer sich das ausgedacht hat, hat nie jemand gefragt.")}</p>
{nine_game(ctx)}
<h2 style="margin-top:80px">{t("Then you play it with a real one", "Dann spielst du es mit einem echten")}</h2>
{modes(ctx, [
    (("First", "Zuerst"), ("Four lamps", "Vier Lampen"),
     ("It lands and fights on the ground. Stay away from its tail, and when it breathes in, put a lamp between it and you.",
      "Er landet und kämpft am Boden. Bleib weg von seinem Schwanz, und wenn er Luft holt, stell eine Lampe zwischen ihn und dich."), "ACT-DRAGON-LAMPS"),
    (("Then", "Dann"), ("The count", "Das Zählen"),
     ("It flies, and you see only its shadow on the grass. At nine, fire falls on everything outside the light.",
      "Er fliegt, und du siehst nur seinen Schatten im Gras. Bei neun fällt Feuer auf alles, was nicht im Licht steht."), "ACT-DRAGON-SAWMILL"),
    (("At last", "Zuletzt"), ("The last light", "Das letzte Licht"),
     ("Its wings blow the lamps out, and somebody has to run with the lantern and light them again. One after another they burn down for good.",
      "Seine Flügel blasen die Lampen aus, und jemand muss mit der Laterne laufen und sie wieder anzünden. Eine nach der anderen brennt für immer herunter."), "ACT-DRAGON-RUN"),
])}
<div class="prose" style="margin-top:56px"><p>{t("How that night ends, we would rather not tell you here.", "Wie diese Nacht ausgeht, verraten wir hier lieber nicht.")}</p></div>
{next_link(ctx, "world/road.html", ("Go on to the road to Illyron", "Weiter zur Straße nach Illyron"))}""")


PAGES = {
    "journey/the-last-cart.html": dict(
        title=("The Last Cart", "Der letzte Karren"), kicker=("The opening", "Der Anfang"),
        lede=("How the game begins: with a carter, a mare, a load of salt and somebody who wants the horse.",
              "So beginnt das Spiel: mit einem Kutscher, einer Stute, einer Ladung Salz und jemandem, der das Pferd haben will."),
        banner=["ACT-CART-RIDE"], body=last_cart),
    "journey/the-closed-gate.html": dict(
        title=("One Gate, One Night", "Ein Tor, eine Nacht"), kicker=("The refugees and the attack on Elmara", "Die Flüchtlinge und der Angriff auf Elmara"),
        lede=("Two hundred people sit in the meadow, the gate is shut, and somebody out there is waiting for it to open.",
              "Zweihundert Menschen sitzen auf der Wiese, das Tor ist zu, und irgendwo da draußen wartet jemand darauf, dass es aufgeht."),
        banner=["PLACE-L04"], body=closed_gate),
    "journey/the-dragon.html": dict(night=True,
        title=("The Dragon", "Der Drache"), kicker=("Boss", "Boss"),
        lede=("The town doesn't wait for it. It lights four lamps and calls it.", "Die Stadt wartet nicht auf ihn. Sie zündet vier Lampen an und ruft ihn."),
        banner=["ACT-DRAGON-RUN"], body=dragon),
}
