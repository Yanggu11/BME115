from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from PIL import Image


def main():
    folder = Path(__file__).resolve().parent
    output = folder / "output"
    output.mkdir(exist_ok=True)
    image = np.array(Image.open(folder / "Mayeur_ID.jpg").convert("RGB"))
    grayscale = image @ np.array([0.2989, 0.5870, 0.1140])
    Image.fromarray(np.rint(grayscale).astype(np.uint8)).save(
        output / "Mayeur_ID_grayscale.png"
    )
    fig, axes = plt.subplots(1, 2, figsize=(10, 5))
    axes[0].imshow(image)
    axes[0].set_title("Original")
    axes[1].imshow(grayscale, cmap="gray", vmin=0, vmax=255)
    axes[1].set_title("Grayscale")
    for axis in axes:
        axis.axis("off")
    fig.tight_layout()
    fig.savefig(output / "practice0a_comparison.png", dpi=150, bbox_inches="tight", pad_inches=0.15)
    plt.show()


if __name__ == "__main__":
    main()
