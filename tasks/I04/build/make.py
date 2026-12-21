import pathlib, textwrap
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
out = pathlib.Path(__file__).parent.parent / "environment/files/paper"; out.mkdir(parents=True, exist_ok=True)
Y = [2019, 2020, 2021, 2022, 2023, 2024, 2025]
def page(n, blocks, draw, title):
    fig = plt.figure(figsize=(8.27, 11.69), facecolor="white"); y = .95
    if title: fig.text(.1, y, title, fontsize=16, weight="bold", family="serif"); y -= .045
    for kind, t in blocks:
        if kind == "fig":
            ax = fig.add_axes([.15, y - .29, .72, .26]); draw[t](ax); y -= .345
        else:
            for line in textwrap.wrap(t, 84): fig.text(.1, y, line, fontsize=10.5, family="serif"); y -= .019
            y -= .013
    fig.savefig(out / f"page-{n}.png", dpi=130); plt.close(fig)
def f1(ax):
    ax.plot(Y, [92, 90, 94, 88, 81, 72, 66], color="#444", marker="o", ms=4, label="Gas"); ax.plot(Y, [31, 38, 47, 58, 70, 84, 97], color="#d98200", marker="s", ms=4, label="Solar")
    ax.set_title("Figure 1. Electricity output, TWh", fontsize=10); ax.set_ylim(0, 110); ax.legend(frameon=False); ax.grid(alpha=.3)
def f2(ax):
    ax.bar(["Spain", "Italy", "Greece", "Portugal"], [14, 21, 9, 11], color="#2d6a8a"); ax.set_title("Figure 2. Battery storage in 2025, GWh", fontsize=10); ax.set_ylim(0, 25); ax.grid(axis="y", alpha=.3)
def f3(ax):
    ax.plot(Y, [410, 365, 330, 372, 310, 255, 220], color="#8a2d3c", marker="o", ms=4); ax.set_title("Figure 3. Battery system cost, EUR per kWh", fontsize=10); ax.set_ylim(0, 450); ax.grid(alpha=.3)
D = dict(f1=f1, f2=f2, f3=f3)
page(1, [("p", "[P1] Southern Europe is changing its power mix faster than most forecasts assumed. This paper looks at four countries and asks whether storage is keeping up with solar."),
 ("p", "[P2] Figure 1 shows the shift. Solar output overtook gas for the first time in 2023 and has stayed ahead since then."), ("fig", "f1"),
 ("p", "[P3] Gas did not decline in a straight line. Output was higher in 2021 than in 2019, before it began to fall."),
 ("p", "[P4] Over the whole period solar output roughly tripled."), ("fig", "f2")], D, "Solar is ahead. Is storage?")
page(2, [("p", "[P5] Storage is spread unevenly (Figure 2). Spain, with the largest solar fleet, also has the most battery capacity, followed by Italy."),
 ("p", "[P6] Greece has the least storage of the four, at less than half of Italy's level."), ("fig", "f3"),
 ("p", "[P7] Costs explain part of the growth. As Figure 3 shows, the cost of a battery system has fallen every year since 2019."),
 ("p", "[P8] In total, the cost has dropped by almost half between 2019 and 2025."),
 ("p", "[P9] We conclude that storage is growing, but that its location depends more on regulation than on the amount of sunshine.")], D, None)
