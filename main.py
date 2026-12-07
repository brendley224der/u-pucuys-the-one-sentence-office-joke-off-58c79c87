"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, exactly one sentence and under
200 characters, to /output/entry.txt.

Pure Python standard library only; no third-party imports.

Revision history (v1 -> v2, a genuine revision, not a cosmetic one):
  v1: "Our office printer only jams on deadline day, which is why IT
       gave it a manager's title."
       The punchline landed, but it stopped at the promotion: the joke
       named the absurd reward without showing it, so the turn felt
       thin against entries with a second, more specific beat.
  v2: "Our office printer only jams on deadline day, which is why IT
       gave it a manager's title and a parking space."
       The revision keeps the setup and the promotion, then adds a
       second, concrete absurdity -- a parking space, the office's most
       jealously guarded perk -- so the punchline escalates instead of
       merely naming the joke. Same sentence count, same length class,
       sharper payoff.
"""

import os

JOKE = (
    "Our office printer only jams on deadline day, which is why IT gave it "
    "a manager's title and a parking space."
)


def validate(joke: str) -> None:
    """Validate the entry line against the bounty rules.

    Raises ValueError with a per-rule message when a rule is violated:
      * non-empty, no surrounding whitespace
      * 1 to 199 characters
      * exactly one sentence (one period, ending the line)
    """
    if not joke or joke.strip() != joke:
        raise ValueError("joke must be non-empty with no surrounding whitespace")
    if not 1 <= len(joke) <= 199:
        raise ValueError(f"joke is {len(joke)} chars, must be 1-199")
    if joke.count(".") != 1 or not joke.endswith("."):
        raise ValueError("joke must be exactly one sentence (one period at the end)")


def main() -> None:
    validate(JOKE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
