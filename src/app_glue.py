# src/app_glue.py
"""
The INTEGRATOR: wires calc + format + (optional) AI into one CLI.

Examples:
  # 1) Greet
  python -m src.app_glue --greet "Jordan"

  # 2) Sum
  python -m src.app_glue --sum 2 3

  # 3) Mean
  python -m src.app_glue --mean 1 2 3 4

  # 4) Tip (mock)
  python -m src.app_glue --tip "pomodoro"

  # 5) Tip (OpenAI, if key installed)
  #   requires .env or environment OPENAI_API_KEY=...
  python -m src.app_glue --tip "pomodoro" --provider openai
"""
from __future__ import annotations
import argparse
from typing import List

from src.components_calc import add, mean
from src.components_format import greet, format_sum, format_mean
from src.components_ai import tip

def parse_args():
    ap = argparse.ArgumentParser(
        prog="glue",
        description="Tiny integration demo: three simple parts wired by one CLI."
    )

    ap.add_argument("--greet", help="Print a greeting for NAME")
    ap.add_argument("--sum", nargs=2, type=float, metavar=("A","B"),
                    help="Add two numbers (A B)")
    ap.add_argument("--mean", nargs="+", type=float, metavar=("N",),
                    help="Average of N numbers (space-separated)")
    ap.add_argument("--tip", help="Ask for a short tip on a TOPIC")
    ap.add_argument("--provider", default="mock", help="AI provider: mock|openai (default: mock)")
    return ap.parse_args()

def main():
    args = parse_args()

    # 1) GREET (pure compose of format)
    if args.greet is not None:
        print(greet(args.greet))
        return

    # 2) SUM (calc -> format)
    if args.sum is not None:
        a, b = args.sum
        s = add(a, b)
        print(format_sum(a, b, s))
        return

    # 3) MEAN (calc -> format)
    if args.mean is not None:
        numbers: List[float] = list(args.mean)
        m = mean(numbers)
        print(format_mean(numbers, m))
        return

    # 4) TIP (AI or mock) — (ai -> format? here we just print)
    if args.tip is not None:
        print(tip(args.tip, provider=args.provider))
        return

    # If no option
    print("Nothing to do. Try one of:\n"
          "  --greet NAME\n"
          "  --sum A B\n"
          "  --mean N N N\n"
          "  --tip TOPIC [--provider openai|mock]")

if __name__ == "__main__":
    main()
