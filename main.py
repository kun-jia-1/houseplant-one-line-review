from pathlib import Path

# Your houseplant's one-line review of you.
# The entry is one line of 189 characters, written in the
# houseplant's voice: three stars, with one scheduling demand.
# Keep the line exactly as given; the program writes it verbatim.
ENTRY = (
    "Three stars. He waters me like a rumor — occasionally, and only "
    "after I have gone limp. The light is fine and the pep talks are "
    "lovely, but I am a plant, not a plot twist: Tuesdays, please."
)

def main() -> None:
    text = ENTRY.strip()
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text + "\n", encoding="utf-8")
    print(text)

if __name__ == "__main__":
    main()
