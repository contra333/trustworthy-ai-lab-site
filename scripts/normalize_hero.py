"""Normalize the two RGB(A) hero candidates to the approved sRGB palette."""

from io import BytesIO
from pathlib import Path

import numpy as np
from PIL import Image, ImageCms


ROOT = Path(__file__).resolve().parents[1] / "assets" / "hero_candidates"
WHITE = (255, 255, 255)
INK = (17, 19, 21)
TEAL = (23, 94, 86)


def normalize(source: Path, destination: Path) -> None:
    with Image.open(source) as image:
        rgba = image.convert("RGBA")
        rgb = rgba.convert("RGB")
        profile = image.info.get("icc_profile")
        if profile:
            rgb = ImageCms.profileToProfile(
                rgb, BytesIO(profile), ImageCms.createProfile("sRGB"), outputMode="RGB"
            )
        # Untagged RGB input uses sRGB. Composite after color conversion.
        rgb = Image.composite(rgb, Image.new("RGB", rgb.size, WHITE), rgba.getchannel("A"))

    pixels = np.asarray(rgb, dtype=np.int32)
    ink_distance = np.sum((pixels - INK) ** 2, axis=2)
    teal_distance = np.sum((pixels - TEAL) ** 2, axis=2)
    output = np.empty(pixels.shape, dtype=np.uint8)
    output[:] = INK
    output[teal_distance < ink_distance] = TEAL
    output[np.all(pixels >= 245, axis=2)] = WHITE
    Image.fromarray(output).save(destination, format="PNG")

    with Image.open(destination) as saved:
        colors = saved.getcolors(maxcolors=3)
        if not colors or any(color not in (WHITE, INK, TEAL) for _, color in colors):
            raise ValueError(f"Unexpected RGB palette in {destination}")
        print(destination.name, saved.size, sorted(colors))


if __name__ == "__main__":
    for concept in ("concept1_topo", "concept4_specimen"):
        normalize(ROOT / "raw" / f"{concept}_raw.png", ROOT / f"{concept}_norm.png")
