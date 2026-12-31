"""Paired reanalysis of lme4 sleepstudy. Run with Python 3.10+."""
import csv
import json
import math
from pathlib import Path
from random import Random
from statistics import mean, median, quantiles

ROOT = Path(__file__).resolve().parent


def load(path):
    participants = {}
    with path.open(newline="") as f:
        for row in csv.DictReader(f):
            subject, day = row["Subject"], int(row["Days"])
            rt = float(row["Reaction"])
            days = participants.setdefault(subject, {})
            if day in days or not subject or not math.isfinite(rt) or rt <= 0:
                raise ValueError(f"Invalid or duplicate observation for {subject}, day {day}")
            days[day] = rt
    if len(participants) != 18 or any(set(d) != set(range(10)) for d in participants.values()):
        raise ValueError("Expected one observation per subject per day across 18 subjects")
    return [participants[k] for k in sorted(participants)]


def summarize(data):
    changes = [p[9] - p[2] for p in data]
    rng = Random(2027)
    # Resample people, keeping the two observations in each pair together.
    draws = [mean(rng.choices(changes, k=len(data))) for _ in range(10000)]
    percentiles = quantiles(draws, n=40, method="inclusive")
    leave_one_out = [mean(changes[:i] + changes[i+1:]) for i in range(len(data))]
    return dict(n=len(data), baseline_ms=mean(p[2] for p in data),
                final_ms=mean(p[9] for p in data), mean_change_ms=mean(changes),
                median_change_ms=median(changes), slower=sum(d > 0 for d in changes),
                lower_ms=percentiles[0], upper_ms=percentiles[-1],
                min_leave_one_out_ms=min(leave_one_out), max_leave_one_out_ms=max(leave_one_out),
                last_three_vs_baseline_ms=mean(mean(p[d] for d in (7,8,9))-p[2] for p in data))


def plot(data, stats):
    from matplotlib import pyplot as plt
    navy, teal, amber = "#112F47", "#00776E", "#AA4A1D"
    plt.rcParams.update({"text.color":navy, "axes.labelcolor":navy, "xtick.color":navy,
                         "ytick.color":navy, "font.size":11, "svg.hashsalt":"sleepstudy"})
    fig, (a,b) = plt.subplots(1,2,figsize=(12,6),gridspec_kw={"width_ratios":[1.5,1]})
    fig.subplots_adjust(left=.08,right=.96,top=.73,bottom=.21,wspace=.23)
    fig.text(.035,.93,"SLEEP RESTRICTION    /    HUMAN VIGILANCE",color=teal,weight="bold")
    fig.text(.035,.84,"Responses slowed for %d of %d participants" % (stats["slower"],len(data)),
             weight="bold",fontsize=23)
    days = list(range(2,10))
    for p in data:
        a.plot(days,[p[d] for d in days],color="#B1C7D4",alpha=.75,lw=1.2)
    a.plot(days,[mean(p[d] for p in data) for d in days],color=teal,lw=3,marker="o")
    a.set(xticks=days,xlabel="Study day",ylabel="Reaction time (ms)")
    a.set_title("Daily means by participant",loc="left",weight="bold",pad=12)
    diffs=sorted(p[9]-p[2] for p in data)
    b.barh(range(len(data)),diffs,color=[teal if d>0 else amber for d in diffs])
    b.axvline(0,color=navy,lw=1)
    b.set(yticks=[],xlabel="Day 9 minus day 2 (ms)")
    b.set_title("Change for each participant",loc="left",weight="bold",pad=12)
    for ax,axis in [(a,"y"),(b,"x")]:
        ax.spines[:].set_visible(False)
        ax.grid(axis=axis,color="#E2E9EC")
        ax.set_axisbelow(True)
        ax.tick_params(length=0,pad=6)
    fig.text(.035,.082,"Left: teal shows the group mean.     Right: positive values indicate slower responses.",fontsize=11)
    fig.text(.035,.035,"Source: lme4 sleepstudy  /  Belenky et al. (2003)  /  3-hour time-in-bed group",color="#506879",fontsize=10)
    fig.savefig(ROOT/"reaction-time.svg",metadata={"Date":None})
    fig.savefig(ROOT/"reaction-time.png",dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    data = load(ROOT/"sleepstudy.csv")
    stats = summarize(data)
    out = json.dumps({key:round(value,3) for key,value in stats.items()},indent=2)
    print(out)
    (ROOT/"results.json").write_text(out+"\n")
    plot(data,stats)
