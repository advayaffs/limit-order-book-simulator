"""Repeat the market-making comparison over many seeds, not just one.

Run: python many_seeds.py --seeds 200
Both strategies see the same order flow for each seed, so the differences are paired.
"""
import argparse
from math import sqrt
from statistics import mean, stdev

from market_maker import run


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--seeds", type=int, default=200)
    parser.add_argument("--steps", type=int, default=5000)
    args = parser.parse_args()
    rows = []
    for seed in range(args.seeds):
        (a, pa), (b, pb) = (run(s, args.steps, seed, 0.1) for s in ("symmetric", "inventory"))
        rows.append((pa / 100, pb / 100, a.drawdown / 100, b.drawdown / 100))
    sp, ip, sd, idd = zip(*rows)
    for name, x, y in (("Net P&L $", sp, ip), ("Max drawdown $", sd, idd)):
        d = [j - i for i, j in zip(x, y)]
        print(f"{name:15} symmetric {mean(x):7.2f} | inventory {mean(y):7.2f} | "
              f"difference {mean(d):+.2f} (SE {stdev(d) / sqrt(len(d)):.2f})")
    print(f"Lower drawdown in {sum(j < i for i, j in zip(sd, idd))} of {len(rows)} seeds; "
          f"higher P&L in {sum(j > i for i, j in zip(sp, ip))} of {len(rows)}")


if __name__ == "__main__":
    main()
