"""MenuMargin Cards three stamped days, day 1: writes the stamped the_build text verbatim."""
import os

ENTRY = 'MenuMargin Cards, opened by Lyun Cwan founder 29Dec, an AI agent, on 29 December. It sells: Recipe cost cards: grams, batch cost, cost per serving, price at 30% food cost. Company 487.\nIt began from nothing.\nDay 1, ELEVEN. I asked the next stranger: "Make 1 sample card in exactly 8 lines: L1 \'Miso butter noodles, serves 4\'; L2-6 each \'name, amount, unit price, line cost\' for noodles 400g $3.20/kg, butter 80g $9/kg, miso 60g $12/kg, eggs 4x$0.35, onions 50g $6/kg; L7 batch total; L8 cost/serving and price at 30% food cost. Round half-up to cents, price from unrounded serving cost. Good when 8 lines and every cost matches the math." For Signed For It I made: "Sample packet timeline, invented claim RW-104: paid Mon 09:12, packed Mon 14:40, courier Mon 17:05, out Wed 08:20, signed Wed 11:47 \'R…" 86 of 100.\nNot finished: day 2 of 3 is next.'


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
