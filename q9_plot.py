from statistics import mean

import matplotlib.pyplot as plt


def read_q5_thread2(path: str):
    put_vals, get_vals, total_vals = [], [], []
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
    return {"put": mean(put_vals), "get": mean(get_vals), "total": mean(total_vals)}


def read_q7_danger_thread2(path: str):
    put_vals, get_vals, total_vals = [], [], []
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
    return {"put": mean(put_vals), "get": mean(get_vals), "total": mean(total_vals)}


def read_q9_thread2(path: str):
    put_vals, get_vals, total_vals = [], [], []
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
    return {"put": mean(put_vals), "get": mean(get_vals), "total": mean(total_vals)}


def main() -> None:
    q5 = read_q5_thread2("q5_times_full_10runs.tsv")
    q7 = read_q7_danger_thread2("q7_compare.tsv")
    q9 = read_q9_thread2("q9_times.tsv")

    metrics = ["put", "get", "total"]
    metric_labels = ["put()", "get()", "Total"]

    v_q5 = [q5[m] for m in metrics]
    v_q7 = [q7[m] for m in metrics]
    v_q9 = [q9[m] for m in metrics]

    x = list(range(len(metrics)))
    width = 0.25

    plt.figure(figsize=(8.2, 4.6))
    b1 = plt.bar(
        [i - width for i in x],
        v_q5,
        width=width,
        color="#3C95CF",
        edgecolor="#2F2F2F",
        linewidth=1.0,
        label="Global lock (get + put)",
    )
    b2 = plt.bar(
        x,
        v_q7,
        width=width,
        color="#10AC4C",
        edgecolor="#2F2F2F",
        linewidth=1.0,
        label="Get unlocked (put locked)",
    )
    b3 = plt.bar(
        [i + width for i in x],
        v_q9,
        width=width,
        color="#F39C12",
        edgecolor="#2F2F2F",
        linewidth=1.0,
        label="Bucket locks (read-only get)",
    )

    plt.xticks(x, metric_labels)
    plt.title("Comparison of all the versions depending on the average time (2 threads)")
    #plt.xlabel("Metric")
    plt.ylabel("Average Time [s]")

    def annotate(bars):
        for bar in bars:
            h = bar.get_height()
            plt.text(
                bar.get_x() + bar.get_width() / 2,
                h,
                f"{h:.3f}",
                ha="center",
                va="bottom",
                fontsize=8,
                weight="bold",
            )

    annotate(b1)
    annotate(b2)
    annotate(b3)

    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig("q9_grouped_bar.pdf")

    print("Q5 averages (2 threads):", q5)
    print("Q7 averages (2 threads):", q7)
    print("Q9 averages (2 threads):", q9)


if __name__ == "__main__":
    main()
