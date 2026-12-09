#!/usr/bin/env python3
"""Fortune Cookie Generator - crack open a virtual fortune cookie.

Run:  python3 fortune_cookie_generator.py [--count N] [--lucky]
"""
import argparse
import random

FORTUNES = [
    "A pleasant surprise is waiting for you.",
    "Your hard work will pay off very soon.",
    "A new opportunity will knock on your door this week.",
    "Good things come to those who code.",
    "You will make a new friend who changes everything.",
    "Adventure awaits you just around the corner.",
    "Your creativity will lead to something amazing.",
    "A journey of a thousand miles begins with a single step.",
    "Someone is thinking of you right now.",
    "Your lucky day is closer than you think.",
    "Patience is your superpower today.",
    "A small act of kindness will return to you tenfold.",
    "You are about to learn something wonderful.",
    "Fortune favours the bold — and you are bold.",
    "The best time to start was yesterday. The second best is now.",
    "Your smile will open doors today.",
    "A dream you have will take a big step forward.",
    "You will find what you have been looking for.",
    "Success is on its way to you.",
    "Trust your instincts — they are right.",
]

LUCKY_NUMBERS = list(range(1, 100))


def crack_cookie():
    """Return one fortune and six lucky numbers."""
    return random.choice(FORTUNES), sorted(random.sample(LUCKY_NUMBERS, 6))


def main():
    parser = argparse.ArgumentParser(description="Crack open a virtual fortune cookie.")
    parser.add_argument("--count", type=int, default=1, help="How many cookies to open")
    parser.add_argument("--lucky", action="store_true", help="Also show lucky numbers")
    parser.add_argument("--demo", action="store_true", help="Non-interactive demo (3 cookies)")
    args = parser.parse_args()

    count = 3 if args.demo else max(1, args.count)
    for i in range(count):
        fortune, numbers = crack_cookie()
        print(f"\n🥠 Fortune Cookie #{i + 1}")
        print(f"   \"{fortune}\"")
        if args.lucky or args.demo:
            print(f"   Lucky numbers: {', '.join(map(str, numbers))}")
    print("\nEnjoy your fortune!")


if __name__ == "__main__":
    main()
