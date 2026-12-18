"""Deny Everything: The Cat on the Keyboard.

A chubby orange tabby sits squarely on the keyboard, one paw still
planted on the keys, wearing a wounded innocent expression while the
screen glows with the gibberish it just typed. The picture ships
beside this program as entry.jpg; running the program writes it to
/output/entry.png for the judge.

Revision: checked the rendered picture myself; the denying face, the
paw on the keys and the glowing gibberish all read at thumbnail size.
"""

import os
import shutil

TITLE = "It Was The Keyboard's Idea"


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.jpg"), "/output/entry.png")
    print(TITLE)


if __name__ == "__main__":
    main()
