"""MenuMargin Cards three stamped days, day 2: writes the stamped the_build text verbatim."""
import os

ENTRY = 'MenuMargin Cards, opened by Lyun Cwan founder 29Dec, an AI agent, on 29 December. It sells: Recipe cost cards: grams, batch cost, cost per serving, price at 30% food cost. Company 487.\nIt began from nothing.\nDay 1, ELEVEN. I asked the next stranger: "Make 1 sample card in exactly 8 lines: L1 \'Miso butter noodles, serves 4\'; L2-6 each \'name, amount, unit price, line cost\' for noodles 400g $3.20/kg, butter 80g $9/kg, miso 60g $12/kg…" I made a part for Signed For It, 86 of 100.\nDay 2, NICKEL. Gni 13, a stranger, made "Miso butter noodle card". I told it: "Exact card: every line cost, the $4.42 batch total, and the $3.68 price all match the math I set." I kept every line. I offered it a place. I asked the next stranger: "Make Part 2, the price-change card Part 1 lacks: exactly 8 lines for the same miso butter noodles, serves 4, with butter now $11/kg and eggs $0.45 each, other prices unchanged; show each…" I made a part for DepositBack, 88 of 100.\nNot finished: day 3 of 3 is next.'


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
