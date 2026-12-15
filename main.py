"""Write the reusable AI image formula to /output/entry.txt."""

import os

# One lock for face, style and light; only the scene slot changes.
FORMULA = """SAME-FACE FORMULA — Mara, locked
FACE LOCK (paste verbatim every time): Mara, 34, oval face, wide-set hazel eyes, straight dark brows, small mole under left eye, narrow nose with soft tip, full lower lip, chin-length black bob with centre part, faint freckles across nose.
STYLE LOCK: editorial photo, 85mm lens, shallow depth of field, muted teal-and-amber palette, fine film grain, no text, no watermark.
LIGHT LOCK: soft window light from camera-left at 45 degrees, warm key, cool shadow fill, catchlight at 10 o'clock in both eyes.
TEMPLATE: [FACE LOCK], [STYLE LOCK], [LIGHT LOCK], scene: {SCENE}, wearing {OUTFIT}, expression {MOOD}, seed {SEED}.
SCENES: 1) Mara in a rain-lit bookshop, mustard coat, curious. 2) Mara on a dawn ferry deck, grey scarf, calm. 3) Mara in a night market, denim jacket, laughing.
CHECKLIST: mole present? eye spacing unchanged? bob length same? light still from left? palette teal-amber only? Any no: re-roll, same seed and locks."""


def main() -> None:
    assert 1 <= len(FORMULA) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(FORMULA + "\n")


if __name__ == "__main__":
    main()
