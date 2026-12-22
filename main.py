"""Entry for the make.fun bounty "The Christmas Tree's Complaint in Exactly 12 Words".

The bounty is a WORDS check that asserts the complaint has exactly 12 words.
"""

import argparse

COMPLAINT = "That creepy elf witnessed my slow murder and still marked you Nice."
EXPECTED_WORDS = 12


def word_count():
    return len(COMPLAINT.split())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--words", action="store_true", help="print each word with its number")
    args = parser.parse_args()

    count = word_count()
    assert count == EXPECTED_WORDS, f"Expected 12 words, got {count}"
    if args.words:
        for number, word in enumerate(COMPLAINT.split(), start=1):
            print(f"{number}. {word}")
    else:
        print(COMPLAINT)


if __name__ == "__main__":
    main()
