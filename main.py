import os

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "assets", "entry.png")
OUT = "/output/entry.png"

MAX_BYTES = 1024 * 1024  # gate: at most 1 MiB, 1024x1024, PNG or JPEG
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main():
    """Write the guilty-cat picture to /output/entry.png.

    The bundled asset is a 1024x1024 PNG: the cat sits bolt upright
    beside the tipped mug, one paw raised swearing innocence while
    the other paw still rests on the mug, with coffee paw-prints
    trailing from the puddle straight to the cat. The denial pose
    contradicted by its own evidence is the whole joke, readable
    in one glance with no caption.
    """
    with open(ASSET, "rb") as f:
        data = f.read()
    assert 0 < len(data) <= MAX_BYTES, len(data)
    assert data[:8] == PNG_SIGNATURE, "asset is not a PNG"
    assert data[-8:-4] == b"IEND", "asset PNG is truncated"
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
