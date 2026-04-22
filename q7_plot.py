from statistics import mean

import matplotlib.pyplot as plt


def read_q5_avgs_thread2(path: str):
    put_vals = []
    get_vals = []
    total_vals = []

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            row = line.split()
            if len(row) != 5:
                continue
            nthread, _run, put_s, get_s, total_s = row
            if int(nthread) != 2:
                continue
            put_vals.append(float(put_s))
            get_vals.append(float(get_s))
            total_vals.append(float(total_s))

    return {
        "put": mean(put_vals),
        "get": mean(get_vals),
        "total": mean(total_vals),
    }


def read_q7_danger_avgs_thread2(path: str):
    put_vals = []
    get_vals = []
    total_vals = []

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            row = line.split()
            if len(row) != 6:
                continue
            mode, nthread, _run, put_s, get_s, total_s = row
            if mode != "danger" or int(nthread) != 2:
                continue
            put_vals.append(float(put_s))
            get_vals.append(float(get_s))
            total_vals.append(float(total_s))

    return {
        "put": mean(put_vals),
        "get": mean(get_vals),
        "total": mean(total_vals),
    }


def main() -> None:
    q5 = read_q5_avgs_thread2("q5_times_full_10runs.tsv")
    q7_danger = read_q7_danger_avgs_thread2("q7_compare.tsv")

    metrics = ["put", "get", "total"]
    labels = ["put()", "get()", "Total Time"]

    before_vals = [q5[m] for m in metrics]
    danger_vals = [q7_danger[m] for m in metrics]

    x = list(range(len(metrics)))
    width = 0.36

    plt.figure(figsize=(7.2, 4.4))

    bars_before = plt.bar(
        [i - width / 2 for i in x],
        before_vals,
        width=width,
        color="#3C95CF",
        edgecolor="#2F2F2F",
        linewidth=1.0,
        label="With Lock (2 threads)",
    )
    bars_danger = plt.bar(
        [i + width / 2 for i in x],
        danger_vals,
        width=width,
        color="#10AC4C",
        edgecolor="#2F2F2F",
        linewidth=1.0,
        label="Without Lock (2 threads)",
    )

    plt.xticks(x, labels)
    plt.title("Average Time Comparison with and without the lock in get() (2 Threads)")
    #plt.xlabel("Metric")
    plt.ylabel("Average Time [s]")

    def annotate(bars):
        for b in bars:
            h = b.get_height()
            plt.text(
                b.get_x() + b.get_width() / 2,
                h,
                f"{h:.3f}",
                ha="center",
                va="bottom",
                fontsize=8,
                weight="bold",
            )

    annotate(bars_before)
    annotate(bars_danger)

    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig("q7_q5_vs_danger_grouped_bar.pdf")

    print("Q5 before averages (2 threads):", q5)
    print("Q7 danger averages (2 threads):", q7_danger)


if __name__ == "__main__":
    main()
