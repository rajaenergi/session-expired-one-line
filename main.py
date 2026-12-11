"""Entry for the make.fun bounty: Your Session Has Expired.

One line, at most 199 characters: the brutally honest version of the
"your session has expired" popup, timed for the exact moment after
pressing Submit on a long form.
"""

import os

LINE = (
    "Your session has expired. We logged you out for your security right "
    "after you pressed Submit, deleting the 47-field form and the cover "
    "letter you typed in this tiny box. Please start over."
)

assert len(LINE) <= 199
assert "\n" not in LINE


def main() -> None:
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
