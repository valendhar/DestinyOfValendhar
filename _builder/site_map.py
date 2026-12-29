"""Navigation tree for the whole site.

Each node: ((english label, german label), path, children)
- path is relative to the language root, e.g. "world/elmara.html"
  (the German copy of every page lives under de/ with the same path)
- a node with children and a path gets a "landing" link plus a dropdown
"""

NAV = [
    (("Home", "Start"), "index.html", []),
    (("The Game", "Das Spiel"), "game/index.html", [
        (("Overview & Pillars", "Überblick & Säulen"), "game/index.html", []),
        (("Combat", "Kampf"), "game/combat.html", []),
        (("The Four Jobs", "Die vier Jobs"), "game/jobs.html", []),
        (("Town Life", "Stadtleben"), "game/town-life.html", []),
    ]),
    (("The Journey", "Die Reise"), "journey/index.html", [
        (("From Portal to Watchtower", "Vom Portal zum Wachturm"), "journey/index.html", []),
        (("The Quest Chain", "Die Questreihe"), "journey/quests.html", []),
        (("The Last Cart", "Der letzte Karren"), "journey/the-last-cart.html", []),
        (("One Gate, One Night", "Ein Tor, eine Nacht"), "journey/the-closed-gate.html", []),
        (("The Alpha", "Der Alpha"), "journey/the-alpha.html", []),
        (("The Dragon", "Der Drache"), "journey/the-dragon.html", []),
    ]),
    (("World", "Welt"), "world/index.html", [
        (("Valendhar", "Valendhar"), "world/index.html", []),
        (("The Story", "Die Geschichte"), "world/story.html", []),
        (("Elmara", "Elmara"), "world/elmara.html", []),
        (("The Wolfwood", "Der Wolfwood"), "world/wolfwood.html", []),
        (("The Road to Illyron", "Die Straße nach Illyron"), "world/road.html", []),
        (("The Wolf's Barrow", "Das Wolfsgrab"), "world/barrow.html", []),
    ]),
    (("Characters", "Figuren"), "characters/index.html", [
        (("People of Elmara", "Die Leute von Elmara"), "characters/index.html", []),
        (("Creatures", "Kreaturen"), "characters/creatures.html", []),
    ]),
    (("Art", "Kunst"), "art/landmarks.html", [
        (("Buildings & Landmarks", "Gebäude & Wahrzeichen"), "art/landmarks.html", []),
        (("Wolfwood & Barrow", "Wolfwood & Hügelgrab"), "art/wolfwood.html", []),
        (("Views", "Ansichten"), "art/views.html", []),
        (("Interiors", "Innenräume"), "art/interiors.html", []),
    ]),
    (("DevLog", "DevLog"), "devlog/index.html", [
        (("Latest", "Neuestes"), "devlog/index.html", []),
        (("Town greyboxing", "Greyboxing der Stadt"), "devlog/greyboxing.html", []),
        (("Dungeon greyboxing", "Greyboxing der Verliese"), "devlog/dungeon.html", []),
        (("Gameplay greyboxing", "Gameplay-Greyboxing"), "devlog/gameplay.html", []),
        (("Interface", "Benutzeroberfläche"), "devlog/ui.html", []),
    ]),
    (("Media", "Medien"), "media/index.html", []),
]


# The header. Each entry opens a panel with a small picture per page; one without sections is a plain link.
# (label, landing page, [(heading or None, section label in NAV)])
MENU = [
    (("The Game", "Das Spiel"), "game/index.html", [(None, "The Game")]),
    (("The Journey", "Die Reise"), "journey/index.html", [(None, "The Journey")]),
    (("World", "Welt"), "world/index.html", [(None, "World")]),
    (("Characters", "Figuren"), "characters/index.html", [(None, "Characters")]),
    (("Art", "Kunst"), "art/landmarks.html", [(None, "Art")]),
    (("Media", "Medien"), "media/index.html", []),
    (("DevLog", "DevLog"), "devlog/index.html", [(None, "DevLog")]),
]

# One picture per page, for the menu panels and the large link to the next page: first one that exists.
PAGE_PIC = {
    "index.html": ["KEYART"],
    "game/index.html": ["GAME-WORLD", "KA-01"], "game/combat.html": ["CO-02", "KA-07"], "game/jobs.html": ["HOME-GUILDS", "VW-04"],
    "game/town-life.html": ["TOWNLIFE-BANNER", "KA-02"],
    "journey/index.html": ["JOURNEY-BANNER", "KA-03"], "journey/quests.html": ["SD-01", "VW-02"], "journey/the-alpha.html": ["ACT-CR-02", "KA-07"],
    "journey/the-last-cart.html": ["ACT-CART-RIDE"], "journey/the-closed-gate.html": ["STORY-S06", "PLACE-L04"], "journey/the-dragon.html": ["ACT-DRAGON-SAWMILL"],
    "world/barrow.html": ["DK-04", "DG-01"],
    "world/index.html": ["WORLD-BANNER"], "world/story.html": ["STORY-S13", "STORY-LAMPS"], "world/elmara.html": ["DAY-NIGHT", "KA-08"],
    "world/wolfwood.html": ["SD-03", "KA-06"], "world/road.html": ["RD-03", "VW-08"],
    "characters/index.html": ["PEOPLE-BANNER", "KA-02"], "characters/creatures.html": ["CREATURES-BANNER", "KA-05"],
    "art/views.html": ["VW-02"], "art/interiors.html": ["IT-01"], "media/index.html": ["KA-03"],
    "art/landmarks.html": ["LAND-NORTHGATE", "DAY-EVENING"], "art/wolfwood.html": ["TOMB-WOLVES", "DK-04"],
    "devlog/index.html": ["DL-69C90E95"], "devlog/greyboxing.html": ["DL-35B0E525"], "devlog/dungeon.html": ["DL-8E675D17"],
    "devlog/gameplay.html": ["DL-6844CB63"], "devlog/ui.html": ["DL-4F529178"],
}


def all_paths(nodes=NAV):
    """Every page path in nav order, with its breadcrumb trail of (en, de) labels."""
    out = []

    def walk(items, trail):
        for label, path, kids in items:
            if path and path not in [p for p, _ in out]:
                out.append((path, trail + [label]))
            walk(kids, trail + [label])

    walk(nodes, [])
    return out
