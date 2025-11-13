
import random
import sys

def roll_once(num_dice, sides):
    return sum(random.randint(1, sides) for _ in range(num_dice))

def format_bar(value, max_value, width=40):
    if max_value == 0:
        return ""
    length = int((value / max_value) * width)
    return "#" * length

def main():
    print("Dice Rolling Simulator")
    try:
        num_dice = int(input("Number of dice per roll (default 1): ") or "1")
        sides = int(input("Number of sides per die (default 6): ") or "6")
        rolls = int(input("How many rolls to simulate (default 1000): ") or "1000")
    except ValueError:
        print("Invalid number entered. Exiting.")
        sys.exit(1)

    if num_dice < 1 or sides < 2 or rolls < 1:
        print("Values must be: num_dice>=1, sides>=2, rolls>=1")
        sys.exit(1)

    print(f"\nSimulating {rolls} rolls of {num_dice}d{sides} ...\n")
    counts = {}
    min_sum = num_dice
    max_sum = num_dice * sides
    for total in range(min_sum, max_sum + 1):
        counts[total] = 0

    for _ in range(rolls):
        s = roll_once(num_dice, sides)
        counts[s] += 1

    max_count = max(counts.values())
    print(f"{'Total':>6} | {'Count':>7} | {'Percent':>7} | Bar")
    print("-" * 60)
    for total in range(min_sum, max_sum + 1):
        cnt = counts[total]
        pct = cnt / rolls * 100
        bar = format_bar(cnt, max_count)
        print(f"{total:6d} | {cnt:7d} | {pct:6.2f}% | {bar}")

    print("\nDone.")
    # optionally export results
    save = input("\nSave results to file? (y/n): ").strip().lower()
    if save in ("y", "yes"):
        fname = input("Filename (default dice_results.txt): ").strip() or "dice_results.txt"
        with open(fname, "w") as f:
            f.write(f"Simulation: {rolls} rolls of {num_dice}d{sides}\n")
            f.write("Total,Count,Percent\n")
            for total in range(min_sum, max_sum + 1):
                cnt = counts[total]
                pct = cnt / rolls * 100
                f.write(f"{total},{cnt},{pct:.4f}\n")
        print(f"Saved to {fname}")

if __name__ == "__main__":
    main()
