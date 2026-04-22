from collections import defaultdict
from statistics import mean

import matplotlib.pyplot as plt


def read_data(path: str):
    data = defaultdict(list)
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            # split() handles spaces and tabs uniformly
            row = line.split()
            if len(row) != 5:
                continue
            nthread, _run, _put, _get, total = row
            data[int(nthread)].append(float(total))
    return data


def main() -> None:
    data = read_data("q5_times_full_10runs.tsv")
    thread_counts = sorted(data.keys())
    avg_total_times = [mean(data[n]) for n in thread_counts]
    bar_colors = ["#3C95CF", "#10AC4C"]

    plt.figure(figsize=(6, 4))
    bars = plt.bar(
        [str(n) for n in thread_counts],
        avg_total_times,
        color=bar_colors[: len(thread_counts)],
        edgecolor="#2F2F2F",
        linewidth=1.0,
    )
    plt.title("Q5 - Average Execution Time (Total) vs Number of Threads")
    plt.xlabel("Number of Threads")
    plt.ylabel("Average Execution Time [s]")

    for bar, val in zip(bars, avg_total_times):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            f"{val:.3f}s",
            ha="center",
            va="bottom",
            fontsize=9,
            weight="bold",
        )

    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig("q5_total_time_bar.pdf")

    for n in thread_counts:
        values = data[n]
        print(
            f"threads={n} total_avg={mean(values):.6f} "
            f"min={min(values):.6f} max={max(values):.6f} n={len(values)}"
        )


if __name__ == "__main__":
    main()
