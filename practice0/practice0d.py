from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from PIL import Image


def main():
    folder = Path(__file__).resolve().parent
    output = folder / "output"
    output.mkdir(exist_ok=True)
    image = np.array(Image.open(folder / "Dress.jpg").convert("RGB"))
    column = 300
    profile = image[:, column, :]
    regions = [(50, 150), (250, 300)]
    averages = [profile[start:stop].mean(axis=0) for start, stop in regions]
    descriptions = ["Brown/tan", "Light bluish gray"]
    for index, ((start, stop), average, description) in enumerate(
        zip(regions, averages, descriptions), start=1
    ):
        print(f"Area {index}: x={column}, {start} <= y < {stop}")
        print(f"Mean RGB: {tuple(np.round(average, 2).tolist())}")
        print(f"Rounded RGB: {tuple(np.rint(average).astype(int).tolist())}")
        print(f"Color appearance: {description}")
    comparison = np.empty((600, 600, 3), dtype=np.uint8)
    comparison[:300] = np.rint(averages[0]).astype(np.uint8)
    comparison[300:] = np.rint(averages[1]).astype(np.uint8)
    Image.fromarray(comparison).save(output / "Dress_top_bottom.png")
    fig, axes = plt.subplots(1, 2, figsize=(13, 7))
    axes[0].imshow(image)
    axes[0].axvline(column, color="orange", linewidth=1)
    for index, (start, stop) in enumerate(regions, start=1):
        axes[0].plot([column, column], [start, stop - 1], linewidth=5, label=f"Area {index}")
        axes[1].axvspan(start, stop, color=f"C{index - 1}", alpha=0.15, label=f"Area {index}: y={start}:{stop}")
    axes[0].set_title("Dress: column x = 300 and sampled areas")
    axes[0].set_xlabel("Column x (zero-based)")
    axes[0].set_ylabel("Row y (zero-based)")
    axes[0].legend()
    for channel, color in enumerate(("red", "green", "blue")):
        axes[1].plot(profile[:, channel], color=color, linewidth=0.8, label=color.title())
    axes[1].set_title("RGB values along column 300")
    axes[1].set_xlabel("Row y (zero-based)")
    axes[1].set_ylabel("RGB intensity")
    axes[1].set_ylim(0, 255)
    axes[1].legend()
    fig.tight_layout()
    fig.savefig(output / "practice0d_rgb_profile.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
