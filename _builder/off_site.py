"""Pictures that stay off the site. The files stay in their folders, but no page finds them, and .gitignore keeps the web copies out of the
published site.

OFF_SITE: pictures that contradict the new story (24 Dec 2026): a knight's grave, the map of Europe, a dragon in the sky. When the new picture
of an ID is filed, take the ID out here and in .gitignore.

SHEET: every design sheet: characters, creatures, costumes, props, buildings, forest, rocks, trees and plants (27 Dec 2026). The site is there to
promote the game, so it shows scenes and portraits, not the working sheets for the models. A new sheet with one of these names stays off the site by itself.
"""
import re

OFF_SITE = {"STORY-01", "STORY-03", "STORY-04", "MAP-EUROPE-250", "WOLFRAM_TURNAROUND", "WOLFRAM_HEAD_VIEWS", "WOLFRAM_EXPRESSIONS"}

SHEET = re.compile(r"_(TURNAROUND|HEAD_VIEWS|EXPRESSIONS|POSES)$"        # people, heroes, creatures: views, faces, moves
                   r"|^(PC|CH)-.*-(C\d|K\d?|W)(-|$)|^NP-(0\d$|CC-)"      # model sheets with hair, clothes and weapons, line-ups of townsfolk
                   r"|^(EN|CR|AN)-"                                      # enemies and animals (their scenes are called ACT-...)
                   r"|^NEW-"                                             # new props, animals, spirits, houses, bridges and plants
                   r"|^(BL|ST|FS|RK|FO|PL)-"                             # buildings, bridges, forest places, rocks, trees, plants
                   r"|^(EX|MK|WS|LT|IN|IM|OBJ|SIGN|AR|GR)-"              # props, signs, arms, costumes
                   r"|^DK-(01B?|03|05|06|07|08)$")                       # building kit and props of the barrow


def off_site(img_id):
    img_id = img_id.strip().upper()
    return img_id in OFF_SITE or bool(SHEET.search(img_id))
