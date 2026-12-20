"""A text message from a very concerned dog, assembled from fragments."""

from pathlib import Path

MAX_LENGTH = 160  # competition limit


def build_message() -> str:
    """Join the dog's message fragments into one line."""
    fragments = [
        "human. the food bowl is empty. ",
        "this is not a drill. ",
        "i have stared at it for four hours. ",
        "please advise. ",
        "also i ate your shoe. ",
        "love, dog",
    ]
    return "".join(fragments)


def main() -> None:
    message = build_message()
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(message, encoding="utf-8")


if __name__ == "__main__":
    main()
