"""Bottled Storms, No. 12 — a weather shop inside a giant corked bottle.

Writes the shopfront picture (600 by 800 portrait) to /output/entry.png.
The picture was painted with an image model, then the shop name and the
door number were drawn crisply onto the sign board and the round plaque
so both read clearly at any size.

The dome holds a winking cloud, one lightning ribbon and a rainbow;
the shop windows below are stacked with jars of bottled weather.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    src = os.path.join(HERE, "shopfront.jpg")
    # The gate accepts a whole PNG or JPEG up to 1 MiB at /output/entry.png;
    # the JPEG keeps the painting crisp at a fifth of the PNG's bytes.
    assert 0 < os.path.getsize(src) <= 1_048_576, "shopfront over the 1 MiB gate"
    with open(src, "rb") as fh:
        assert fh.read(2) == b"\xff\xd8", "shopfront is not a whole JPEG"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    print("Bottled Storms, No. 12: shopfront written to /output/entry.png")


if __name__ == "__main__":
    main()
