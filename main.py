"""Save the Oversalted Soup: writes one short rescue plan to /output/entry.txt."""

import os

ENTRY = (
    "1. Ladle 2 cups broth into a jug; freeze it to season rice later.\n"
    "2. Stir in 3 cups hot water, 2 peeled potatoes in 1-cm cubes, and 1 grated carrot. Simmer 12 minutes until tender.\n"
    "3. Mash half the potato cubes against the pot side to thicken; stir 1 minute.\n"
    "4. Add 2 teaspoons lemon juice or vinegar, 1 teaspoon sugar, and 1 tablespoon olive oil. Simmer 2 minutes, then taste.\n"
    "5. If still salty, add hot water 1 cup at a time (or 1 cup cooked unsalted rice), simmering 1 minute each time.\n"
    "Why it works: removing broth and adding unsalted water and vegetables dilutes the salt; acid, sugar and fat soften its taste."
)


def validate(text):
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= 780, "entry must be 1 to 780 characters"
    text.encode("utf-8")
    words = text.split()
    assert len(words) <= 120, "rescue plan must be at most 120 words"
    lines = text.split("\n")
    assert len(lines) == 6, "plan must be 5 steps plus the why-it-works line"
    for n in range(1, 6):
        assert lines[n - 1].startswith(f"{n}. "), f"step {n} missing"
        assert any(ch.isdigit() for ch in lines[n - 1]), f"step {n} needs a real amount or time"
    assert lines[-1].startswith("Why it works:"), "must end with the why-it-works line"
    assert "http" not in text.lower(), "no links allowed"


def main():
    validate(ENTRY)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
