from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle
from PIL import Image


def main():
    folder = Path(__file__).resolve().parent
    output = folder / "output"
    output.mkdir(exist_ok=True)
    image = np.array(Image.open(folder / "Blocks.jpg").convert("RGB"))
    points = [(300, 150), (300, 400)]
    colors = [image[y, x] for x, y in points]
    width = 10
    averages = [
        image[y - width:y + width, x - width:x + width].mean(axis=(0, 1))
        for x, y in points
    ]
    for label, point, color, average in zip(
        ("Top", "Bottom"), points, colors, averages
    ):
        print(f"{label} pixel at {point}: {tuple(int(v) for v in color)}")
        print(f"{label} 20x20 mean RGB: {tuple(np.round(average, 3).tolist())}")
    print(f"Pixels exactly equal: {np.array_equal(colors[0], colors[1])}")
    print(f"Maximum pixel channel difference: {np.abs(colors[0].astype(int) - colors[1].astype(int)).max()}")
    print(f"Area means exactly equal: {np.array_equal(averages[0], averages[1])}")
    print("The sampled colors are nearly identical grays, but are not exactly equal.")
    for name, values in (("pixels", colors), ("areas", averages)):
        comparison = np.empty((600, 600, 3), dtype=np.uint8)
        comparison[:300] = np.rint(values[0]).astype(np.uint8)
        comparison[300:] = np.rint(values[1]).astype(np.uint8)
        Image.fromarray(comparison).save(output / f"Blocks_{name}_top_bottom.png")
    fig, axis = plt.subplots(figsize=(8, 6))
    axis.imshow(image)
    for index, (x, y) in enumerate(points, start=1):
        axis.plot(x, y, "+", color="orange", markersize=16)
        axis.add_patch(Rectangle((x - 10, y - 10), 20, 20, fill=False, edgecolor="orange"))
        axis.text(x + 18, y, f"{index}: ({x}, {y})", color="orange")
    axis.set_title("Blocks: RGB samples and 20 x 20 regions")
    axis.axis("off")
    fig.tight_layout()
    fig.savefig(output / "practice0c_samples.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
