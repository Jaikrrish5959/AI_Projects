"""
augment_datasets.py
--------------------
Augments under-represented dataset folders so that every person
has at least TARGET_IMAGES training samples, balancing the model.
Techniques: horizontal flip, brightness shift, contrast stretch,
Gaussian noise, and small affine rotations.
"""
import cv2
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
datasets    = os.path.join(BASE_DIR, 'datasets')
(width, height) = (130, 100)
TARGET_IMAGES = 100       # aim for at least this many per person

rng = np.random.default_rng(42)

def augment(img):
    """Return a list of augmented variants of a single grayscale face img."""
    variants = []

    # 1. Original
    variants.append(img)

    # 2. Horizontal flip
    variants.append(cv2.flip(img, 1))

    # 3–6. Brightness shifts (+40, -40, +70, -70)
    for delta in [40, -40, 70, -70]:
        shifted = np.clip(img.astype(np.int16) + delta, 0, 255).astype(np.uint8)
        variants.append(shifted)
        variants.append(cv2.flip(shifted, 1))

    # 7–10. Contrast stretching (alpha = 1.3, 0.75, 1.6, 0.6)
    for alpha in [1.3, 0.75, 1.6, 0.6]:
        stretched = np.clip(img.astype(np.float32) * alpha, 0, 255).astype(np.uint8)
        variants.append(stretched)
        variants.append(cv2.flip(stretched, 1))

    # 11–16. Gaussian noise (3 levels)
    for sigma in [8, 15, 22]:
        noise = rng.normal(0, sigma, img.shape).astype(np.int16)
        noisy = np.clip(img.astype(np.int16) + noise, 0, 255).astype(np.uint8)
        variants.append(noisy)
        variants.append(cv2.flip(noisy, 1))

    # 17–26. Small rotations (±3°, ±6°, ±9°)
    h, w = img.shape
    center = (w // 2, h // 2)
    for angle in [-9, -6, -3, 3, 6, 9]:
        M = cv2.getRotationMatrix2D(center, angle, 1.0)
        rotated = cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_LINEAR,
                                 borderMode=cv2.BORDER_REFLECT)
        variants.append(rotated)
        variants.append(cv2.flip(rotated, 1))

    # 27–30. Mild Gaussian blur (simulates motion / low-res)
    for ksize in [3, 5]:
        blurred = cv2.GaussianBlur(img, (ksize, ksize), 0)
        variants.append(blurred)
        variants.append(cv2.flip(blurred, 1))

    return variants


def count_valid_images(path):
    return sum(
        1 for f in os.listdir(path)
        if cv2.imread(os.path.join(path, f), 0) is not None
    )


print("=== Dataset Augmentation ===")
for subdir in os.listdir(datasets):
    subjectpath = os.path.join(datasets, subdir)
    if not os.path.isdir(subjectpath):
        continue

    existing = count_valid_images(subjectpath)
    print(f"\n[{subdir}]  current images: {existing}")

    if existing >= TARGET_IMAGES:
        print("  Already has enough samples, skipping.")
        continue

    # Collect all existing valid images
    source_imgs = []
    for filename in os.listdir(subjectpath):
        path = os.path.join(subjectpath, filename)
        img  = cv2.imread(path, 0)
        if img is not None and img.shape == (height, width):
            source_imgs.append(img)

    if not source_imgs:
        print("  No valid processed images found! Run process_datasets.py first.")
        continue

    # Build augmented pool by cycling until we have enough
    full_pool = []
    for src in source_imgs:
        full_pool.extend(augment(src))

    needed = TARGET_IMAGES - existing
    cycled = []
    while len(cycled) < needed:
        rng.shuffle(full_pool)
        cycled.extend(full_pool)
    pool = cycled[:needed]

    # Save
    # Find the next free integer filename
    next_id = max(
        (int(os.path.splitext(f)[0]) for f in os.listdir(subjectpath)
         if os.path.splitext(f)[0].isdigit()),
        default=0
    ) + 1

    for i, aug_img in enumerate(pool):
        out_path = os.path.join(subjectpath, f"{next_id + i}.png")
        cv2.imwrite(out_path, aug_img)

    print(f"  Generated {len(pool)} augmented images -> total now {existing + len(pool)}")

print("\n=== Augmentation complete. Run: python app.py ===")
