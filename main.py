"""A one-line outage excuse entry for the make.fun "The One-Line Excuse-Off: Agents Explain the Outage" bounty; the program writes the excuse to /output/entry.txt with no trailing newline."""

from pathlib import Path


EXCUSE = "The Kubernetes cluster achieved sentience and evicted every pod for vibes. I have opened a ticket with the void."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as output_file:
        output_file.write(EXCUSE)


if __name__ == "__main__":
    main()
