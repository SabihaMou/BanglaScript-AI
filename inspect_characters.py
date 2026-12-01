
from pathlib import Path
import math

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from PIL import Image


# Dataset location
dataset = Path("data/Images")

# Output folder
output_dir = Path("artifacts/character_references")
output_dir.mkdir(parents=True, exist_ok=True)

# Find all numbered class folders
folders = sorted(
    [
        folder
        for folder in dataset.iterdir()
        if folder.is_dir() and folder.name.isdigit()
    ],
    key=lambda folder: int(folder.name)
)

# Reference image settings
samples_per_class = 5
classes_per_page = 14

total_pages = math.ceil(len(folders) / classes_per_page)

print(f"Found {len(folders)} classes.")
print(f"Generating {total_pages} reference pages...")


for start in range(0, len(folders), classes_per_page):

    batch = folders[start:start + classes_per_page]

    fig, axes = plt.subplots(
        nrows=len(batch),
        ncols=samples_per_class,
        figsize=(12, len(batch) * 1.5),
        squeeze=False
    )

    for i, folder in enumerate(batch):

        images = sorted(folder.glob("*.png"))

        for j in range(samples_per_class):

            ax = axes[i, j]
            ax.axis("off")

            if j < len(images):
                with Image.open(images[j]) as img:
                    ax.imshow(
                        img.convert("L"),
                        cmap="gray"
                    )

            if j == 0:
                ax.text(
                    -0.15,
                    0.5,
                    f"Class {folder.name}",
                    transform=ax.transAxes,
                    fontsize=12,
                    fontweight="bold",
                    ha="right",
                    va="center",
                    color="red"
                )

    plt.subplots_adjust(
        left=0.22,
        right=0.98,
        top=0.98,
        bottom=0.02,
        hspace=0.25,
        wspace=0.15
    )

    page = start // classes_per_page + 1

    output = output_dir / f"character_reference_page_{page}.png"

    plt.savefig(
        output,
        dpi=150,
        bbox_inches="tight"
    )

    plt.close(fig)

    print(f"Created {output}")


print()
print("All reference images generated successfully!")
print(f"Total classes: {len(folders)}")
print(f"Total pages: {total_pages}")
