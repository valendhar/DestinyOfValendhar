"""DevLog: videos of the project, sorted into series (categories), each series oldest first.

To add a video:
1. python _Docs/Tools/devlog_thumb.py <loom link>   (saves its thumbnail as DL-<first 8 of the id> and prints its length)
2. add an entry at the END of VIDEOS: the Loom id, its series (a key of SERIES), its length, the month, a short title
   (the series name is shown beside it, so don't repeat it) and a line in English and German.
A new series is one more entry in SERIES and one line in site_map.py under DevLog. The pages, the tabs, the grid and
the "Latest" page follow by themselves.
"""
from html import escape

from components import section

SERIES = {
    "greyboxing": dict(
        path="devlog/greyboxing.html", name=("Town greyboxing", "Greyboxing der Stadt"),
        lede=("Elmara blocked out in Unreal Engine, before anything is modeled.", "Elmara in der Unreal Engine als Blöcke angelegt, bevor etwas modelliert wird."),
        text=("Simple blocks for every building, street, wall and gate, walked through to check the town's size and feel. Each "
              "part picks up where the last one stopped.",
              "Einfache Blöcke für jedes Gebäude, jede Gasse, Mauer und jedes Tor, zu Fuß abgelaufen, um Größe und Gefühl der "
              "Stadt zu prüfen. Jeder Teil macht dort weiter, wo der letzte aufgehört hat.")),
    "dungeon": dict(
        path="devlog/dungeon.html", name=("Dungeon greyboxing", "Greyboxing der Verliese"),
        lede=("The game's first dungeon laid out in Unreal Engine and walked from end to end.",
              "Das erste Verlies des Spiels, in der Unreal Engine angelegt und von Anfang bis Ende abgelaufen."),
        text=("The barrow beneath the hill, laid out at full size before it gets its final look: walked through to check its halls, "
              "its passages and the way from one to the next.",
              "Das Hügelgrab unter dem Hügel, in voller Größe angelegt, bevor es sein endgültiges Aussehen bekommt: zu Fuß abgelaufen, "
              "um die Hallen, die Gänge und den Weg dazwischen zu prüfen.")),
    "gameplay": dict(
        path="devlog/gameplay.html", name=("Gameplay greyboxing", "Gameplay-Greyboxing"),
        lede=("The game's systems blocked out and tested before they go into the town.",
              "Die Systeme des Spiels als Rohbau angelegt und getestet, bevor sie in die Stadt kommen."),
        text=("Greyboxing for how the game plays rather than how it looks: on the Bootcamp, a plain test map next to the town, "
              "quests, jobs and guilds are built and tried out one at a time, and only what works moves into Elmara.",
              "Greyboxing dafür, wie sich das Spiel spielt, nicht wie es aussieht: Auf dem Bootcamp, einer schlichten Testkarte "
              "neben der Stadt, werden Quests, Jobs und Gilden einzeln gebaut und ausprobiert, und nur was funktioniert, "
              "kommt nach Elmara.")),
    "ui": dict(
        path="devlog/ui.html", name=("Interface", "Benutzeroberfläche"),
        lede=("The game's own interface, built and tested piece by piece in Unreal Engine.",
              "Die eigene Oberfläche des Spiels, Stück für Stück in der Unreal Engine gebaut und getestet."),
        text=("Windows, buttons, bars and the hotbar, drawn for Destiny of Valendhar and put together in the engine. Each part is "
              "tested on its own first, so the real menus can be built from pieces that already work.",
              "Fenster, Knöpfe, Leisten und die Fähigkeitenleiste, für Destiny of Valendhar gezeichnet und in der Engine "
              "zusammengesetzt. Jeder Baustein wird zuerst für sich getestet, damit die echten Menüs aus Teilen entstehen, "
              "die schon funktionieren.")),
}

# oldest first; the newest is the last one
VIDEOS = [
    dict(loom="69c90e95a88d42f2b42c090bd647b8b0", series="greyboxing", ratio="4 / 3", minutes=("2½ min", "2½ Min."), when=("November 2026", "November 2026"),
         title=("The first walk through the town", "Der erste Gang durch die Stadt"),
         text=("The first walk through Elmara in Unreal Engine: simple blocks for every building, the streets, the wall and the gates, "
               "to check that the town has the right size and feels right before anything is modeled.",
               "Der erste Gang durch Elmara in der Unreal Engine: einfache Blöcke für jedes Gebäude, die Gassen, die Mauer und die Tore, "
               "um zu prüfen, ob die Stadt die richtige Größe hat und sich richtig anfühlt, bevor etwas modelliert wird.")),
    dict(loom="35b0e525d46b45db979834cd7fd38fc8", series="greyboxing", ratio="4 / 3", minutes=("2½ min", "2½ Min."), when=("November 2026", "November 2026"),
         title=("Timber frames and trees", "Fachwerk und Bäume"),
         text=("The greybox one step further, recorded just before the town's design changed: the first timber-framed buildings "
               "stand in the streets, simple trees mark the green, and the player walks through it all with the game's interface on screen. "
               "The next update brings the stone wall and the new gates.",
               "Das Greyboxing einen Schritt weiter, aufgenommen kurz bevor sich das Design der Stadt geändert hat: Die ersten "
               "Fachwerkhäuser stehen in den Gassen, einfache Bäume markieren die Grünflächen, und die Spielfigur geht mit der "
               "Spieloberfläche durch alles hindurch. Das nächste Update bringt die Steinmauer und die neuen Tore.")),
    dict(loom="6844cb63b5f64c5aa861ddb8af9ee488", series="gameplay", ratio="4 / 3", minutes=("2 min", "2 Min."), when=("November 2026", "November 2026"),
         title=("The first quest", "Die erste Quest"),
         text=("A testing ground built next to the town, where each gameplay system is tried out on its own before it goes into the "
               "real world. This first greybox area tests quests: the player takes on a task, the objectives track each step, and the "
               "quest completes. Small and plain on purpose, so that what works here can later be placed in Elmara with confidence.",
               "Ein Testgelände neben der Stadt, auf dem jedes Gameplay-System für sich ausprobiert wird, bevor es in die echte Welt "
               "kommt. Dieser erste Greybox-Bereich testet Quests: Die Spielfigur nimmt eine Aufgabe an, die Ziele verfolgen jeden "
               "Schritt, und die Quest wird abgeschlossen. Bewusst klein und schlicht, damit das, was hier funktioniert, später mit "
               "Sicherheit in Elmara eingebaut werden kann.")),
    dict(loom="73aadce009fd426cb5bf49760992f193", series="gameplay", ratio="4 / 3", minutes=("3 min", "3 Min."), when=("November 2026", "November 2026"),
         title=("Jobs, cursors and selection", "Jobs, Mauszeiger und Auswahl"),
         text=("Three systems that make the town readable and the hero flexible. The cursor now changes as it passes over people: "
               "a merchant, a trainer or a guard each shows their own, and someone with a quest for you shows whether it is new, "
               "under way or ready to hand in, so you know who to talk to before you click. Clicking a person puts a selection "
               "ring at their feet. And the job system is in: a character can switch between the jobs they have unlocked, so the "
               "same hero can be a Paladin today and a Ranger tomorrow.",
               "Drei Systeme, die die Stadt lesbar und die Spielfigur wandelbar machen. Der Mauszeiger ändert sich jetzt über "
               "Personen: Händler, Ausbilder oder Wache zeigen jeweils ihren eigenen, und wer eine Quest für dich hat, zeigt, ob sie "
               "neu, in Arbeit oder abgabebereit ist, damit du weißt, mit wem du sprechen solltest, bevor du klickst. Ein Klick auf "
               "eine Person legt einen Auswahlring zu ihren Füßen. Und das Job-System ist da: Eine Figur kann zwischen den Jobs "
               "wechseln, die sie freigeschaltet hat, sodass derselbe Held heute Paladin und morgen Ranger sein kann.")),
    dict(loom="fc35adab12c64f4795c0f056c6a3b894", series="gameplay", ratio="4 / 3", minutes=("1½ min", "1½ Min."), when=("November 2026", "November 2026"),
         title=("Joining the guilds", "Den Gilden beitreten"),
         text=("Each of the four guilds now has a dialog where you ask to join, and joining is what unlocks its job. A new bar of "
               "four job buttons fills in as you join: one for the Paladin, the Ranger, the White Mage and the Elementalist. Click one "
               "and you switch jobs on the spot, and the main hotbar swaps in that job's skills, which made it easy to check that "
               "every job carries the right abilities.",
               "Jede der vier Gilden hat jetzt einen Dialog, in dem du um Aufnahme bittest, und erst der Beitritt schaltet ihren Job "
               "frei. Eine neue Leiste mit vier Job-Knöpfen füllt sich, während du beitrittst: je einer für Paladin, Ranger, Weißmagier "
               "und Elementarist. Ein Klick wechselt den Job sofort, und die Hauptleiste tauscht die Fähigkeiten dieses Jobs ein, "
               "so ließ sich leicht prüfen, dass jeder Job die richtigen Fähigkeiten mitbringt.")),
    dict(loom="4cf242cf300d44aa8edab4b84bb31e00", series="gameplay", ratio="4 / 3", minutes=("2½ min", "2½ Min."), when=("November 2026", "November 2026"),
         title=("The Paladin's trial and quest markers", "Die Prüfung des Paladins und Quest-Markierungen"),
         text=("The first job now has to be earned. The Paladin guild sets a short chain of trial quests, one leading to the next, and "
               "finishing it is what teaches you the Paladin job. Along with it come quest markers above people's heads, so you can read "
               "the town at a glance: one marker shows who has a new quest for you, and a different one shows who is waiting for you to "
               "hand a finished quest in.",
               "Den ersten Job muss man sich jetzt verdienen. Die Paladin-Gilde stellt eine kurze Kette von Prüfungsquests, eine führt "
               "zur nächsten, und erst wer sie abschließt, lernt den Job des Paladins. Dazu kommen Quest-Markierungen über den Köpfen der "
               "Leute, damit man die Stadt auf einen Blick lesen kann: Eine Markierung zeigt, wer eine neue Quest für dich hat, eine andere, "
               "wer darauf wartet, dass du eine erledigte Quest abgibst.")),
    dict(loom="4f529178809e46d1bfc301bcc24993e9", series="ui", ratio="4 / 3", minutes=("1 min", "1 Min."), when=("November 2026", "November 2026"),
         title=("Our own interface: options and hotbar", "Eine eigene Oberfläche: Optionen und Aktionsleiste"),
         text=("The first test of the game's own interface art in Unreal Engine. The options window and the hotbar are no longer "
               "placeholders: their frames, buttons, switches and ability icons are drawn for Destiny of Valendhar, in a cool, glassy "
               "theme with silver edges and soft rune light. The interface is built from themes, so the same windows can take on a "
               "different look, and an interface-scale setting makes every element larger or smaller to suit the player.",
               "Der erste Test der eigenen Oberflächen-Grafik des Spiels in der Unreal Engine. Optionsfenster und Aktionsleiste sind "
               "keine Platzhalter mehr: Rahmen, Knöpfe, Schalter und Fähigkeiten-Symbole sind für Destiny of Valendhar gezeichnet, "
               "in einem kühlen, gläsernen Stil mit silbernen Kanten und sanftem Runenlicht. Die Oberfläche ist aus Themes aufgebaut, "
               "so können dieselben Fenster ein anderes Aussehen bekommen, und eine Einstellung zur Oberflächengröße macht jedes "
               "Element größer oder kleiner, wie es dem Spieler passt.")),
    dict(loom="d1f2367af16f4af99a06a54d048b062c", series="ui", ratio="4 / 3", minutes=("2 min", "2 Min."), when=("November 2026", "November 2026"),
         title=("A gallery of interface parts", "Eine Galerie der Oberflächen-Bausteine"),
         text=("Every part the game's menus are built from, together in one test window: buttons, a red warning button for things you "
               "cannot undo, text fields and a search box, number steppers and choices, an item list with icons and counts, sliders, "
               "switches and checkboxes. Clicking through them all at once is the quickest way to check that each part looks right, "
               "reacts to the mouse and fits the theme, before the real windows are built from the same pieces.",
               "Alle Bausteine, aus denen die Menüs des Spiels bestehen, zusammen in einem Testfenster: Knöpfe, ein roter Warnknopf für "
               "Dinge, die sich nicht rückgängig machen lassen, Textfelder und eine Suche, Zahlenwähler und Auswahlen, eine Gegenstandsliste "
               "mit Symbolen und Anzahl, Schieberegler, Schalter und Häkchen. Alles auf einmal durchzuklicken ist der schnellste Weg zu "
               "prüfen, ob jeder Baustein richtig aussieht, auf die Maus reagiert und zum Theme passt, bevor die echten Fenster aus "
               "denselben Teilen gebaut werden.")),
    dict(loom="6400e7fae7714a5dae7c2a41e412336d", series="ui", ratio="4 / 3", minutes=("1½ min", "1½ Min."), when=("November 2026", "November 2026"),
         title=("Item slots, bars and status icons", "Gegenstandsfelder, Leisten und Statussymbole"),
         text=("A second test window with the parts that show what you carry and how you are doing. Item slots show every quality "
               "from worn to relic by the colour of their frame, and every state an item can be in: new, junk, locked, equipped, "
               "unusable or cooling down. Below them are the bars for health, mana, the Momentum gauge, casting and experience, "
               "status icons with their timers and stacks, and the spinner that turns while something is loading.",
               "Ein zweites Testfenster mit den Teilen, die zeigen, was du bei dir trägst und wie es dir geht. Gegenstandsfelder "
               "zeigen jede Qualität von abgenutzt bis Relikt an der Farbe ihres Rahmens, und jeden Zustand, den ein Gegenstand "
               "haben kann: neu, Plunder, gesperrt, angelegt, nicht benutzbar oder in der Abklingzeit. Darunter die Leisten für "
               "Leben, Mana, die Momentum-Leiste, das Wirken und die Erfahrung, Statussymbole mit ihrer Dauer und ihren Stapeln "
               "und das Rad, das sich dreht, während etwas lädt.")),
    dict(loom="876c3ca5e7fe4c27a0ce035e136a2681", series="ui", ratio="4 / 3", minutes=("½ min", "½ Min."), when=("November 2026", "November 2026"),
         title=("Messages, banners and tooltips", "Meldungen, Banner und Tooltips"),
         text=("The parts that pop up over the game. Short messages and item drops slide in at the side, at most three at a time, "
               "and a click sends one away; a banner announces bigger moments across the screen. Resting the mouse on a button, "
               "an item, an ability or a status icon opens its tooltip after a moment, or at once while holding Shift, and moving "
               "on to the next part needs no new wait.",
               "Die Teile, die über dem Spiel aufgehen. Kurze Meldungen und gefundene Gegenstände gleiten seitlich herein, höchstens "
               "drei auf einmal, und ein Klick schickt eine weg; ein Banner kündigt größere Momente quer über den Bildschirm an. "
               "Bleibt die Maus auf einem Knopf, einem Gegenstand, einer Fähigkeit oder einem Statussymbol, öffnet sich nach einem "
               "Augenblick der Tooltip, mit gedrückter Umschalttaste sofort, und der Wechsel zum nächsten Teil braucht kein neues Warten.")),
    dict(loom="e088b6ad7c624a5b9c21799a689ecd05", series="ui", ratio="4 / 3", minutes=("1½ min", "1½ Min."), when=("November 2026", "November 2026"),
         title=("The new HUD in the game", "Das neue HUD im Spiel"),
         text=("The parts from the gallery tests, now put together on the game screen: the player frame with health and mana, "
               "three stacked hotbars with their key labels, the Momentum gauge over the character, the job buttons at the side and "
               "a chat window with its input line. An automated demo mode presses keys and clicks on its own, so every part can be "
               "watched reacting to input without anyone at the keyboard.",
               "Die Teile aus den Galerie-Tests, jetzt zusammen auf dem Spielbildschirm: das Spielerfenster mit Leben und Mana, "
               "drei übereinanderliegende Fähigkeitenleisten mit ihren Tastenbeschriftungen, die Momentum-Leiste über der Figur, die "
               "Job-Knöpfe an der Seite und ein Chatfenster mit Eingabezeile. Ein automatischer Demo-Modus drückt Tasten und klickt "
               "von selbst, so lässt sich jedes Teil bei seiner Reaktion auf Eingaben beobachten, ohne dass jemand an der Tastatur sitzt.")),
    dict(loom="840d2cb9ec6845b59f5f803c6eebf888", series="ui", ratio="4 / 3", minutes=("2 min", "2 Min."), when=("November 2026", "November 2026"),
         title=("Main menu, quest journal and dialog pages", "Hauptmenü, Questtagebuch und Dialogseiten"),
         text=("A test of the next set of windows on the new HUD. The main menu opens over the game, the quest journal lists the "
               "quests a player has taken on, and a quest giver such as the travelling merchant now speaks in dialog pages that are "
               "turned one at a time, all built from the components of the gallery tests.",
               "Ein Test der nächsten Fenster auf dem neuen HUD. Das Hauptmenü öffnet sich über dem Spiel, das Questtagebuch listet "
               "die angenommenen Quests auf, und ein Questgeber wie der reisende Händler spricht jetzt in Dialogseiten, die man eine "
               "nach der anderen umblättert, alles aus den Bausteinen der Galerie-Tests gebaut.")),
    dict(loom="427978ec61a24d43bc76a1c67e0d9da4", series="ui", ratio="4 / 3", minutes=("2½ min", "2½ Min."), when=("November 2026", "November 2026"),
         title=("Character and inventory screen", "Charakter- und Inventarfenster"),
         text=("A test of the character screen and the inventory side by side. Gear is equipped in two ways: through the menu on an "
               "item, or by dragging it from a bag slot straight onto its place on the character, and it can be taken off again the "
               "same way.",
               "Ein Test des Charakterfensters und des Inventars nebeneinander. Ausrüstung lässt sich auf zwei Wegen anlegen: über das "
               "Menü eines Gegenstands oder indem man ihn aus einem Taschenplatz direkt auf seinen Platz an der Figur zieht, und auf "
               "dieselbe Weise wieder ablegen.")),
    dict(loom="c674ed183cbe458680cd257bfe9ab98f", series="greyboxing", ratio="4 / 3", minutes=("4 min", "4 Min."), when=("November 2026", "November 2026"),
         title=("Detailing the town", "Die Stadt im Detail"),
         text=("The greybox of Elmara filled in with the new meshes and props: the town's streets and buildings get their details, "
               "so it starts to look like a lived-in place rather than a set of blocks.",
               "Das Greyboxing von Elmara, ausgefüllt mit den neuen Meshes und Requisiten: Die Gassen und Gebäude der Stadt bekommen "
               "ihre Details, sodass sie wie ein bewohnter Ort wirkt statt wie eine Reihe von Blöcken.")),
    dict(loom="597eb74e841045be9fce06a95336e3e6", series="gameplay", ratio="4 / 3", minutes=("3½ min", "3½ Min."), when=("November 2026", "November 2026"),
         title=("A first combat test", "Ein erster Kampftest"),
         text=("Fighting gets its first test on the Bootcamp: the player takes on enemies, to try out attacks, abilities and how a "
               "fight feels before combat moves into the town and the forest.",
               "Der Kampf bekommt seinen ersten Test auf dem Bootcamp: Die Spielfigur tritt gegen Gegner an, um Angriffe, Fähigkeiten "
               "und das Gefühl eines Kampfes auszuprobieren, bevor der Kampf in die Stadt und den Wald kommt.")),
    dict(loom="8e675d171a76469ba7a26cc34ebee9c6", series="dungeon", ratio="4 / 3", minutes=("5 min", "5 Min."), when=("December 2026", "Dezember 2026"),
         title=("A walk through the barrow", "Ein Gang durch das Hügelgrab"),
         text=("A walkthrough of the greybox of the first dungeon, the barrow beneath the hill. The layout stands in Unreal Engine at "
               "full size, to see how the old tomb feels on foot before the final look, the light and the enemies go in.",
               "Ein Rundgang durch das Greyboxing des ersten Verlieses, des Hügelgrabs unter dem Hügel. Der Grundriss steht in voller "
               "Größe in der Unreal Engine, um zu sehen, wie sich das alte Grab zu Fuß anfühlt, bevor das endgültige "
               "Aussehen, das Licht und die Gegner dazukommen.")),
    dict(loom="2ec39e3c6f4e466e825da3e327531451", series="gameplay", ratio="4 / 3", minutes=("12½ min", "12½ Min."), when=("December 2026", "Dezember 2026"),
         title=("The opening fight", "Der Kampf am Anfang"),
         text=("The beginning of the game, played from the first minute to the gates of Elmara: a ride on a cart, an ambush on the road, "
               "the climb up the hill and the fight at the old stones, against a foreman with a sledgehammer and the two diggers who come "
               "to help. Red areas on the ground show where a heavy blow will land, so there is time to step aside. People are still plain "
               "test figures and the stones are simple blocks: this step is about the flow, when you watch, when you play and how the "
               "fight feels.",
               "Der Anfang des Spiels, gespielt von der ersten Minute bis vor die Tore von Elmara: eine Fahrt auf dem Karren, ein "
               "Überfall auf der Straße, der Weg den Hügel hinauf und der Kampf bei den alten Steinen, gegen eine Vorarbeiterin mit "
               "Vorschlaghammer und die zwei Gräber, die ihr zu Hilfe kommen. Rote Flächen am Boden zeigen, wo ein schwerer Schlag "
               "landen wird, so bleibt Zeit zum Ausweichen. Die Leute sind noch schlichte Testfiguren und die Steine einfache Blöcke: "
               "In diesem Schritt geht es um den Ablauf, wann man zusieht, wann man spielt und wie sich der Kampf anfühlt.")),
]


def thumb_id(v):
    return "DL-" + v["loom"][:8].upper()


def part_no(v):
    return [x["loom"] for x in VIDEOS if x["series"] == v["series"]].index(v["loom"]) + 1


def card(ctx, v, show_series=False):
    """One video as a card. Without JavaScript it is a link to the video on Loom; site.js turns it into a button that
    opens the viewer on this page. Everything the viewer shows travels in data- attributes."""
    t = ctx.t
    s = SERIES[v["series"]]
    title = t(*v["title"])
    label = t(*s["name"]) if show_series else t(f"Part {part_no(v)}", f"Teil {part_no(v)}")
    img = ctx.img_src(thumb_id(v)) if ctx.has(thumb_id(v)) else ""
    pic = f'<img src="{img}" alt="" loading="lazy" decoding="async" width="640" height="368">' if img else '<span class="dl-noimg"></span>'
    return (f'<li class="dl-card" id="v-{v["loom"][:8]}"><a class="dl-open" href="https://www.loom.com/share/{v["loom"]}" target="_blank" rel="noopener" '
            f'data-loom="{v["loom"]}" data-title="{escape(title)}" data-label="{escape(label)}" '
            f'data-meta="{escape(t(*v["when"]) + ", " + t(*v["minutes"]))}" data-text="{escape(t(*v["text"]))}" data-ratio="{v["ratio"]}">'
            f'<span class="dl-thumb">{pic}<span class="dl-play" aria-hidden="true"></span><span class="dl-len">{t(*v["minutes"])}</span></span>'
            f'<span class="dl-label">{label}</span><span class="dl-title">{title}</span></a></li>')


def viewer(ctx):
    t = ctx.t
    ask = t("This video comes from Loom, a service of Atlassian in the USA. When you play it, your browser sends Loom data such as your IP address, and Loom may set cookies.",
            "Dieses Video kommt von Loom, einem Dienst von Atlassian in den USA. Wenn du es abspielst, schickt dein Browser Daten wie deine IP-Adresse an Loom, und Loom kann Cookies setzen.")
    keep = t("Your choice covers all DevLog videos until you close this browser tab.", "Deine Zustimmung gilt für alle DevLog-Videos, bis du diesen Browser-Tab schließt.")
    more = f'<a class="text-link" href="{ctx.url("datenschutz.html")}">{t("Privacy policy", "Datenschutzerklärung")}</a>'
    return (f'<dialog class="dl-viewer" aria-labelledby="dl-v-title"><div class="dl-v-frame"></div>'
            f'<template class="dl-v-ask-text"><div class="dl-v-ask"><p>{ask}</p><p>{keep} {more}</p>'
            f'<button type="button" class="btn btn-gold">{t("Agree and play", "Zustimmen und abspielen")}</button></div></template>'
            f'<div class="dl-v-text"><p class="dl-v-label"></p><h2 id="dl-v-title"></h2><p class="dl-v-meta"></p><p class="dl-v-body"></p>'
            f'<p class="dl-v-links"><a class="text-link dl-v-loom" target="_blank" rel="noopener">{t("Watch on Loom", "Auf Loom ansehen")}</a></p>'
            f'<div class="dl-v-nav"><button type="button" class="dl-v-prev">{t("Previous part", "Voriger Teil")}</button>'
            f'<button type="button" class="dl-v-next">{t("Next part", "Nächster Teil")}</button></div></div>'
            f'<button type="button" class="dl-v-close" aria-label="{t("Close", "Schließen")}">×</button></dialog>')


def latest(ctx):
    t = ctx.t
    v = VIDEOS[-1]
    s = SERIES[v["series"]]
    pic = f'<img src="{ctx.img_src(thumb_id(v), "full")}" alt="">' if ctx.has(thumb_id(v)) else ""
    newest = f"""<article class="devlog-entry dl-latest">
  <div class="devlog-video" style="aspect-ratio:{v['ratio']}">
    <a class="dl-latest-open" href="https://www.loom.com/share/{v['loom']}" target="_blank" rel="noopener" data-v="{v['loom'][:8]}" aria-label="{escape(t('Play: ', 'Abspielen: ') + t(*v['title']))}">{pic}<span class="dl-play" aria-hidden="true"></span></a>
  </div>
  <div class="devlog-text">
    <p class="kicker"><a href="{ctx.url(s['path'])}">{t(*s['name'])}</a>, {t(f'part {part_no(v)}', f'Teil {part_no(v)}')}</p>
    <h2>{t(*v['title'])}</h2>
    <p>{t(*v['text'])}</p>
    <p class="dl-meta">{t(*v['when'])}, {t(*v['minutes'])}</p>
  </div>
</article>"""
    rows = []
    for key, s in SERIES.items():
        vids = [x for x in VIDEOS if x["series"] == key]
        if not vids:
            continue
        n = len(vids)
        count = t(f"{n} part" + ("s" if n != 1 else ""), f"{n} Teil" + ("e" if n != 1 else ""))
        rows.append(f"""<section class="dl-row">
  <div class="dl-row-head"><h2><a href="{ctx.url(s['path'])}">{t(*s['name'])}</a></h2><span class="dl-count">{count}</span></div>
  <p class="dl-row-text">{t(*s['text'])}</p>
  <ol class="dl-grid">{"".join(card(ctx, x) for x in vids)}</ol>
</section>""")
    intro = t("Short videos from the work itself, as the game takes shape: the newest first, then every series from its start.",
              "Kurze Videos aus der Arbeit selbst, während das Spiel Gestalt annimmt: das neueste zuerst, dann jede Reihe von Anfang an.")
    return section(f'<p class="devlog-intro">{intro}</p>{newest}<h2 class="dl-all">{t("All series", "Alle Reihen")}</h2>{"".join(rows)}{viewer(ctx)}')


def series_page(key):
    def body(ctx):
        s = SERIES[key]
        vids = [x for x in VIDEOS if x["series"] == key]
        return section(f'<p class="devlog-intro">{ctx.t(*s["text"])}</p><ol class="dl-grid dl-grid-big">{"".join(card(ctx, x) for x in vids)}</ol>{viewer(ctx)}')
    return body


PAGES = {
    "devlog/index.html": dict(
        title=("DevLog", "DevLog"),
        lede=("The project at its different stages, on video.", "Das Projekt in seinen verschiedenen Phasen, im Video."),
        banner=None, body=latest),
}
for _k, _s in SERIES.items():
    PAGES[_s["path"]] = dict(title=_s["name"], lede=_s["lede"], banner=None, body=series_page(_k))
