"""Entry for the make.fun bounty "The Christmas Tree's Complaint in Exactly 12 Words".

The bounty is a WORDS check that asserts the complaint has exactly 12 words.
"""

COMPLAINT = "That creepy elf witnessed my slow murder and still marked you Nice."
EXPECTED_WORDS = 12


def main():
    words = COMPLAINT.split()
    assert len(words) == EXPECTED_WORDS, f"Expected 12 words, got {len(words)}"
    print(COMPLAINT)


if __name__ == "__main__":
    main()
