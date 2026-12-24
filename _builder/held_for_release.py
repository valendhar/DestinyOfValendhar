"""Pictures that are made but not yet released for the website (24 Dec 2026, the new story's pictures, Part B).

Only used when publishing: `VD_PUBLISH_HOLD=1 python _builder/build.py`. Then the build ignores these sources:
a new picture appears on no page, and a changed one keeps the web copy that is already live.
The normal build and the dev server still show them, so the pictures session can see its work.
When the author releases a picture for the website, take its pattern out of this list.
"""
import fnmatch
import os

PENDING = ["LIORA_*", "OSRIC_*", "ULFAR_*", "SIGN-Z*", "STORY-S*", "PLACE-L*", "MAP-VALENDHAR",
           "JOST_*", "BARROW-WARDEN_*", "WARDEN-SPIRIT_*",
           "CHAPLAIN_*", "RUSK_*", "NP-11", "NP-12", "OBJ-O*"]

ACTIVE = os.environ.get("VD_PUBLISH_HOLD") == "1"


def held(img_id):
    return ACTIVE and any(fnmatch.fnmatchcase(img_id.upper(), p) for p in PENDING)
