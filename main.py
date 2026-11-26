# Museum of the Year 3000 - one-line entry builder
# Judge criteria (from competition.yaml):
#  1. On-subject: museum label beside an ordinary object from today
#  2. Joke lands on first read, laugh in the line itself
#  3. Humour from year-3000 misreading: true + absurd about what it was for
#  4. Reads like a real museum label: short, straight-faced, confident
#  5. Fresh object/angle, not the obvious first joke
#
# Candidate 1: "USB cable, c. 2024: a short serpent that fed electricity to a glowing rectangle, and was lost more often than it was used."
#   scores: c1=5 c2=3 c3=3 c4=4 c5=3  -> serpent image is cute but "glowing rectangle" is a well-worn phone joke
# Candidate 2: "Self-checkout scanner, c. 2025: a shrine where shoppers performed their own labour, then waited to be accused of stealing."
#   scores: c1=5 c2=5 c3=5 c4=4 c5=5  -> fresh object; unpaid labour + suspicion is true and absurd; lands instantly
# Candidate 3: "AirPods case, c. 2024: a tiny coffin for two plastic ear-worms, opened hourly to check if they had died."
#   scores: c1=5 c2=4 c3=4 c4=3 c5=4  -> coffin image works, "ear-worms" feels forced, less deadpan
# Candidate 4: "IKEA Allen key, c. 2023: a bent metal tooth that built entire homes, then vanished the moment anything needed tightening."
#   scores: c1=5 c2=4 c3=4 c4=5 c5=5  -> very fresh and label-like, but the vanishing payoff is softer than candidate 2's accusation
#
# Winner: Candidate 2 (self-checkout scanner) - strongest on criteria 2, 3 and 5.

import os

# Revision 1: drop the "shrine" metaphor (explains itself); state the unpaid-work fact plainly so the accusation lands harder.
# Revision 2: full museum voice - "terminal", "Citizens", full stop after the date, "verdict" for deadpan authority; trusts the reader, no throat-clearing.
LINE = "Self-checkout terminal, c. 2025. Citizens scanned their own groceries, unpaid, then awaited the machine's verdict on whether they had stolen them."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
