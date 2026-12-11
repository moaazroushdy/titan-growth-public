#!/usr/bin/env python3
"""Offer and unit-economics arithmetic for a TITAN run.

Usage examples:
    python3 scripts/offer_math.py value --dream 9 --likelihood 6 --delay 4 --effort 7
    python3 scripts/offer_math.py unit --price 1500 --delivery-cost 300 --cac 250 --buyers 40
    python3 scripts/offer_math.py content --videos-per-day 1 --days 90 --views 1200 --rpm 0.4

Every number printed is arithmetic from the inputs, never a market claim.
"""
import argparse


def value(args):
    numerator = args.dream * args.likelihood
    denominator = max(args.delay, 0.1) * max(args.effort, 0.1)
    score = numerator / denominator
    print(f"value score = ({args.dream} x {args.likelihood}) / ({args.delay} x {args.effort}) = {score:.2f}")
    print("Lever with the most room (highest score if improved by 1):")
    levers = {
        "dream outcome": numerator / denominator * (1 / args.dream) if args.dream else 0,
        "perceived likelihood": numerator / denominator * (1 / args.likelihood) if args.likelihood else 0,
        "time delay": -numerator / (denominator * args.delay) if args.delay else 0,
        "effort and sacrifice": -numerator / (denominator * args.effort) if args.effort else 0,
    }
    for name, delta in sorted(levers.items(), key=lambda item: -abs(item[1])):
        print(f"  {name}: {delta:+.2f} per unit change")
    print("Pick ONE lever. Moving four at once is a plan nobody can execute.")


def unit(args):
    gross = args.price - args.delivery_cost
    margin = gross / args.price * 100 if args.price else 0
    contribution = gross * args.buyers - args.cac * args.buyers
    breakeven = args.fixed / gross if gross else float("inf")
    print(f"gross margin per unit = {args.price} - {args.delivery_cost} = {gross:.2f} ({margin:.1f}%)")
    print(f"revenue = {args.price} x {args.buyers} = {args.price * args.buyers:.2f}")
    print(f"contribution after acquisition = {contribution:.2f}")
    print(f"break-even volume (fixed {args.fixed}) = {breakeven:.1f} units")
    if gross <= 0:
        print("WARNING: delivery costs more than the price. No volume fixes this.")


def content(args):
    videos = args.videos_per_day * args.days
    views = videos * args.views
    money = views / 1000 * args.rpm
    print(f"pieces = {args.videos_per_day}/day x {args.days} days = {videos}")
    print(f"views = {videos} x {args.views} = {views:,}")
    print(f"ad revenue at RPM {args.rpm} = {views:,}/1000 x {args.rpm} = {money:.2f}")
    if money < 50:
        print("Under 50 in the period: ads alone cannot be the plan. The money has to come from an offer.")


def main():
    parser = argparse.ArgumentParser(description="Offer and unit economics arithmetic.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_value = sub.add_parser("value", help="score the four value-equation levers (1-10 each)")
    p_value.add_argument("--dream", type=float, required=True)
    p_value.add_argument("--likelihood", type=float, required=True)
    p_value.add_argument("--delay", type=float, required=True, help="1 = instant, 10 = very slow")
    p_value.add_argument("--effort", type=float, required=True, help="1 = effortless, 10 = very hard")
    p_value.set_defaults(func=value)

    p_unit = sub.add_parser("unit", help="margin, contribution and break-even")
    p_unit.add_argument("--price", type=float, required=True)
    p_unit.add_argument("--delivery-cost", type=float, required=True)
    p_unit.add_argument("--cac", type=float, default=0)
    p_unit.add_argument("--buyers", type=float, default=1)
    p_unit.add_argument("--fixed", type=float, default=0)
    p_unit.set_defaults(func=unit)

    p_content = sub.add_parser("content", help="what a content cadence can pay in ads")
    p_content.add_argument("--videos-per-day", type=float, required=True)
    p_content.add_argument("--days", type=float, required=True)
    p_content.add_argument("--views", type=float, required=True)
    p_content.add_argument("--rpm", type=float, required=True, help="revenue per 1000 views")
    p_content.set_defaults(func=content)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
