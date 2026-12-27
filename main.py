"""Bottled Storms, No. 12: weather sold by the jar on The Street.

The shop is a single enormous corked bottle standing on cobblestones.
Inside its glass dome a sleepy storm cloud winks at passers-by.
Sparkle rain falls from that cloud toward a shelf of tiny jars.
One golden lightning ribbon zigzags beside the cloud's cheek.
A small rainbow arches over miniature clouds inside the bottle.
Below the dome, a painted board carries the name BOTTLED STORMS.
A round cream plaque beside the teal door carries the number 12.
Both shop windows glow amber with corked jars of bottled weather.
Some jars hold puffs of cloud, others hold suns or rainbows.
Flower pots and lanterns crowd the step in front of the door.
The whole building sits inside a 600 by 800 portrait frame.
Nothing is cropped: cork, bottle shoulders and pavement all show.
This program copies that finished painting to the output path.
The painting began as an image-model picture with a blank sign.
Its lettering and door number were then drawn on crisply by hand
so the name and number stay readable even at thumbnail size.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "shopfront.jpg")
OUTPUT = "/output/entry.png"
GATE_BYTES = 1_048_576
EXPECTED_WIDTH = 600
EXPECTED_HEIGHT = 800


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Read width and height from the JPEG start-of-frame marker."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("shopfront picture is not a JPEG")
    offset = 2
    while offset + 9 < len(data):
        if data[offset] != 0xFF:
            raise ValueError("damaged JPEG marker stream")
        marker = data[offset + 1]
        length = struct.unpack(">H", data[offset + 2 : offset + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2):
            height = struct.unpack(">H", data[offset + 5 : offset + 7])[0]
            width = struct.unpack(">H", data[offset + 7 : offset + 9])[0]
            return width, height
        offset += 2 + length
    raise ValueError("JPEG frame marker not found")


def main() -> None:
    with open(PICTURE, "rb") as handle:
        data = handle.read()
    if not 0 < len(data) <= GATE_BYTES:
        raise ValueError("shopfront picture is outside the size gate")
    width, height = jpeg_size(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(f"expected 600x800 portrait, found {width}x{height}")
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(PICTURE, OUTPUT)
    print(f"Bottled Storms, No. 12: {width}x{height} shopfront at {OUTPUT}")


if __name__ == "__main__":
    main()
