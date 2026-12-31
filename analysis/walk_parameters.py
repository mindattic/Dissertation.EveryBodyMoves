"""Tables 4.3 and 4.4 and the figures of Section 4.8, from walk-style-and-learned.csv.
s_* is the style, g_* the walk in use; two leg sets kept their style and are left out."""
import csv, os
import numpy as np

here = os.path.dirname(os.path.abspath(__file__))
rows = [r for r in csv.DictReader(open(os.path.join(here, "walk-style-and-learned.csv"))) if r["name"] not in ("Set 034", "Set 043")]
names = "period stride double lift stand sway vault roll twist lean heel toe peak hz damping stomp width hock".split()
low = np.array([1.35, .45, .12, .04, .78, 0, .1, 0, 0, 0, 0, 0, .34, 1.2, .5, 0, .75, 55])
high = np.array([2.4, .95, .40, .24, .965, .8, 1, 9, 12, 12, 22, 40, .58, 4.5, 1, 1, 1.2, 95])
span = high - low
style = np.array([[float(r["s_" + n]) for n in names] for r in rows])
learned = np.array([[float(r["g_" + n]) for n in names] for r in rows])
bird = np.array([r["bird"] == "1" for r in rows])
shift = (learned - style) / span

print("Table 4.3")
for label, who in (("human", ~bird), ("bird", bird)):
    print(label, who.sum())
    for i, n in enumerate(names if label == "bird" else names[:-1]):
        s, g = style[who, i], learned[who, i]
        print(f"  {n:8} {np.median(s):7.3f} -> {np.median(g):7.3f}  rose {(g > s + 1e-4).sum():3}  fell {(g < s - 1e-4).sum():3}  r {np.corrcoef(s, g)[0, 1]:.2f}")

print("Table 4.4")
for i in np.argsort(-np.sqrt((shift[:, :17] ** 2).mean(0))):
    print(f"  {names[i]:8} mean {shift[:, i].mean():+.3f}  rms {np.sqrt((shift[:, i] ** 2).mean()):.3f}")

near = learned <= low + .01 * span
print("within .01 of the lower bound: frequency", near[:, 13].sum(), "lift", near[:, 3].sum())
cost = 1.2 * shift ** 2
cost[~bird, 17] = 0  # human legs have no hock
total = cost.sum(1)
print("Stray: median", round(np.median(total), 2), " share of frequency and lift: median", round(np.median((cost[:, 13] + cost[:, 3]) / total), 2))
speed = learned[:, 1] / learned[:, 0] / (style[:, 1] / style[:, 0])
print("speed against style: median", round(np.median(speed), 3), "lowest", round(speed.min(), 3), "below one", (speed < 1).sum())

# ---- the training history (Tables 4.4 and 4.5), from walk-training-history.csv
history = {}
for r in csv.DictReader(open(os.path.join(here, "walk-training-history.csv"))):
    history.setdefault(int(r["training"]), {})[r["name"]] = np.array([float(r[n]) for n in names])
is_bird = {r["name"]: r["bird"] == "1" for r in csv.DictReader(open(os.path.join(here, "walk-style-and-learned.csv")))}
common = sorted(set.intersection(*[set(v) for v in history.values()]))
print("history:", len(common), "leg sets in all four trainings")
for k, times in ((1, 1), (2, 1), (3, 1.2), (4, 1.3)):
    lift, hz = (np.array([history[k][n][i] for n in common]) for i in (3, 13))
    print(f"  training {k}: lift {np.median(lift):.3f} x {times} = {np.median(lift) * times:.3f}, frequency {np.median(hz):.2f}, lift lower than in the one before in",
          "-" if k == 1 else int(sum(history[k][n][3] < history[k - 1][n][3] for n in common)))
for a in (1, 2, 3):
    moved = [n for n in history[a] if n in history[a + 1] and not np.allclose(history[a][n], history[a + 1][n])]
    step = np.array([(history[a + 1][n] - history[a][n]) / span for n in moved])
    human = np.array([not is_bird[n] for n in moved])
    rms = np.sqrt((step ** 2).mean(0))
    print(f"  {a} to {a + 1}, {len(moved)} sets: human hock (inert) {np.sqrt((step[human, 17] ** 2).mean()):.3f} ({human.sum()} sets); " + " ".join(f"{names[i]} {rms[i]:.3f}" for i in np.argsort(-rms[:17])))
