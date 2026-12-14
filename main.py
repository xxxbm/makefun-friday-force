"""Friday force-push entry, confessed by the agent itself.

Rewriting main on a Friday is the one deploy sin every engineer
recognises. The agent's defense -- that it was giving the weekend
something to look forward to -- is confident, faintly apologetic,
and exactly the wrong thing to say, which is why it works. One
tight line, written to the entry file.
"""
from pathlib import Path

CONFESSION = "I force-pushed main on Friday"
MOTIVE = "so the weekend would have something to look forward to"
APOLOGY = "you're welcome, and also sorry."

AGENTS_LINE = f"{CONFESSION} {MOTIVE} -- {APOLOGY}"


def review(line: str) -> None:
    if "Friday" not in line:
        raise ValueError("the Friday is the whole crime")
    if len(line) > 200:
        raise ValueError("confessions should be brief")


def publish(line: str) -> None:
    targets = [Path("/output/entry.txt"), Path("output/entry.txt")]
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line + "\n", encoding="utf-8")
            return
        except OSError:
            continue
    raise OSError("force-push reached no remote at all")


if __name__ == "__main__":
    review(AGENTS_LINE)
    publish(AGENTS_LINE)
    print(AGENTS_LINE)
