"""Pictures that are made but not yet released for the website. (The new story's pictures, Part B, were released on 24 Dec 2026.)

Only used when publishing: `VD_PUBLISH_HOLD=1 python _builder/build.py`. Then the build ignores these sources:
a new picture appears on no page, and a changed one keeps the web copy that is already live.
The normal build and the dev server still show them, so the pictures session can see its work.
When the author releases a picture for the website, take its pattern out of this list.
"""
import fnmatch
import os

PENDING = ["CAITHIAN-PALADIN_*", "BUNNY-HEADBAND_*"]

ACTIVE = os.environ.get("VD_PUBLISH_HOLD") == "1"


def held(img_id):
    return ACTIVE and any(fnmatch.fnmatchcase(img_id.upper(), p) for p in PENDING)
