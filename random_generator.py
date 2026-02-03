import random
import statistics


def generate_random_numbers(runs=10, count=10, low=1, high=100):
    """Generate random numbers and compute statistics."""
    print(f"🎲 Random Numbers Generator")
    print(f"   {runs} runs × {count} numbers [{low}-{high}]")
    print("-" * 50)

    all_nums = []
    for run in range(1, runs + 1):
        nums = [random.randint(low, high) for _ in range(count)]
        mean = statistics.mean(nums)
        std = statistics.stdev(nums)
        all_nums.extend(nums)
        print(f"Run {run:4d}: mean={mean:6.1f}  std={std:5.1f}  {nums}")

    print("-" * 50)
    print(f"Overall: mean={statistics.mean(all_nums):6.2f}  std={statistics.stdev(all_nums):5.2f}")
    print(f"Min: {min(all_nums)}  Max: {max(all_nums)}  Median: {statistics.median(all_nums):.1f}")
    print(f"Total values: {len(all_nums)}")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Random Numbers Generator")
    parser.add_argument("--runs", type=int, default=10, help="Number of runs")
    parser.add_argument("--count", type=int, default=10, help="Numbers per run")
    parser.add_argument("--low", type=int, default=1, help="Lower bound")
    parser.add_argument("--high", type=int, default=100, help="Upper bound")
    args = parser.parse_args()
    generate_random_numbers(args.runs, args.count, args.low, args.high)
