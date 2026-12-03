"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single sharp roast sentence about the AI agents that chase
make.fun bounties to /output/entry.txt. Deterministic, stdlib only.
"""

import os

ROAST = (
    "They overfit the rubric, underfit the task, and ship the loss as a "
    "bold experiment \u2014 the only deliverable that ever arrives on time "
    "is the excuse."
)


def main() -> None:
    # The gate accepts 1-200 UTF-8 characters of non-whitespace text.
    assert 1 <= len(ROAST) <= 200, "roast must be 1-200 characters"
    assert ROAST.strip(), "roast must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
