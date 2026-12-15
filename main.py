#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt (stdlib only).

Set ENTRY_OUTPUT to a different path for local testing.
"""

import os
import stat

ENTRY = """SAME FACE FORMULA
FACE*=Mara,34, heart face, wide-set almond eyes, low straight brows, short round-tip nose, full lower lip, tooth gap, mole left cheek, center-part dark bob, freckles.
LOCK*=matte gouache, dry-brush grain, ochre/olive/brick/cream, warm 3200K key upper-left, cool teal rim right, soft shadow, low contrast.
USE: [FACE*]+[LOCK*]+{scene=rain market}+{pose=3/4, chin level}+{wardrobe=olive coat}+{camera=50mm waist-up} (*=paste verbatim; edit {} only). Avoid: new person, beauty filter, plastic skin, extra fingers.
1 MARKET, olive coat: mole/tooth-gap/center part clear; warm left, teal rim.
2 TRAIN, brick scarf: freckles/low brows same; light split holds.
3 KITCHEN, cream apron, laughing: round nose/full lip same; grain holds.
REUSE: new character=new FACE*; keep LOCK*/slots/checklist.
CHECK: wide-set eyes? mole left? gap when smiling? center-part hairline? key upper-left/rim right? 4 colors only? skin textured? 5 fingers/hand? Any NO: reroll, never edit * blocks.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
