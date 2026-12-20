"""Write one funny line a toddler says while negotiating with a parent.

Candidates considered while drafting:
- eyes just practicing blinking very slowly, so one more story for training
- eating one broccoli if it says sorry first, then two stories for bravery
- resting a face on the floor while supervising with eyes closed
- the moon has to go to sleep first, and peeking costs another story
  (chosen: real toddler contract logic, bedtime plus one-more-story in a
  single spoken line, joke lands on the first read)
"""

import os

LINE = (
    "Okay, I'll sleep, but the moon goes first, and if it peeks in "
    "my window, that's one more story, deal?"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
