"""Generate the report diagrams (architecture, processing flow, ECG schematic)."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Polygon

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "diagrams")
os.makedirs(OUT, exist_ok=True)

NAVY  = "#12355B"
TEAL  = "#1B7F79"
GREY  = "#5A6B7B"
LIGHT = "#EAF2F8"
AMBER = "#C97B00"
RED   = "#B23A48"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.edgecolor": GREY,
    "axes.labelcolor": NAVY,
    "text.color": NAVY,
})


def box(ax, x, y, w, h, title, lines, fc=LIGHT, ec=NAVY, lw=1.2, title_size=10.2,
        ls="-", title_color=None):
    p = FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                       boxstyle="round,pad=0.02,rounding_size=0.10",
                       linewidth=lw, edgecolor=ec, facecolor=fc, linestyle=ls, zorder=3)
    ax.add_patch(p)
    ax.text(x, y + h * 0.17, title, ha="center", va="center", fontsize=title_size,
            fontweight="bold", color=title_color or NAVY, zorder=4)
    if lines:
        ax.text(x, y - h * 0.20, "\n".join(lines), ha="center", va="center",
                fontsize=8.2, color=GREY, linespacing=1.35, zorder=4)


def arrow(ax, x1, y1, x2, y2, color=NAVY, ls="-", lw=1.4, rad=0.0):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=13,
                                 linewidth=lw, color=color, linestyle=ls, zorder=2,
                                 connectionstyle=f"arc3,rad={rad}"))


# ---------------------------------------------------------------- architecture
def architecture():
    fig, ax = plt.subplots(figsize=(13.2, 6.4))
    ax.set_xlim(0, 13.2); ax.set_ylim(0, 6.4); ax.axis("off")

    ax.text(0.2, 6.05, "ECG R-peak detection and heart-rate analysis",
            fontsize=15, fontweight="bold", color=NAVY)
    ax.text(0.2, 5.66, "Implemented MATLAB pipeline and planned machine-learning extension",
            fontsize=9.6, color=GREY)

    band = FancyBboxPatch((0.15, 3.05), 12.9, 2.28,
                          boxstyle="round,pad=0.02,rounding_size=0.12",
                          facecolor="#F7FAFC", edgecolor="#C7D5E0", linewidth=1.0, zorder=0)
    ax.add_patch(band)
    ax.text(0.45, 5.06, "IMPLEMENTED  |  MATLAB", fontsize=9.2, fontweight="bold",
            color=TEAL, zorder=2)

    y = 4.02
    xs = [1.55, 4.05, 6.55, 9.05, 11.55]
    box(ax, xs[0], y, 2.15, 1.18, "ECG record",
        ["single lead", "100 Hz  ·  source TBP"], fc="#FFFFFF")
    box(ax, xs[1], y, 2.15, 1.18, "Preprocessing",
        ["pass 1: LP 40 Hz", "pass 2: HP 0.5 Hz", "zero-phase filtfilt"])
    box(ax, xs[2], y, 2.15, 1.18, "R-peak detection",
        ["local maximum +", "fixed absolute threshold"])
    box(ax, xs[3], y, 2.15, 1.18, "RR & heart rate",
        ["RR = diff(peaks)/fs", "HR = 60 / mean(RR)"])
    box(ax, xs[4], y, 2.15, 1.18, "Output",
        ["annotated waveforms", "BPM and RR series"], fc="#FFFFFF")

    for i in range(4):
        arrow(ax, xs[i] + 1.09, y, xs[i + 1] - 1.09, y, color=TEAL, lw=1.6)

    fut = FancyBboxPatch((0.15, 0.35), 12.9, 1.92,
                         boxstyle="round,pad=0.02,rounding_size=0.12",
                         facecolor="#FFFDF7", edgecolor="#E8D3A8", linewidth=1.0,
                         linestyle=(0, (4, 3)), zorder=0)
    ax.add_patch(fut)
    ax.text(0.45, 2.02, "PLANNED  |  not implemented in the submitted project",
            fontsize=9.2, fontweight="bold", color=AMBER, zorder=2)

    y2 = 1.33
    fxs = [2.55, 6.05, 9.65]
    box(ax, fxs[0], y2, 2.55, 1.02, "Feature extraction",
        ["RR statistics, HRV,", "morphology"], fc="#FFFFFF", ec=AMBER, ls=(0, (4, 3)))
    box(ax, fxs[1], y2, 2.55, 1.02, "ML classifier",
        ["SVM / k-NN / ensemble", "on labelled beats"], fc="#FFFFFF", ec=AMBER, ls=(0, (4, 3)))
    box(ax, fxs[2], y2, 2.55, 1.02, "Arrhythmia class",
        ["normal / abnormal", "or AAMI N-S-V-F-Q"], fc="#FFFFFF", ec=AMBER, ls=(0, (4, 3)))

    for i in range(2):
        arrow(ax, fxs[i] + 1.29, y2, fxs[i + 1] - 1.29, y2, color=AMBER, ls=(0, (4, 3)))
    arrow(ax, xs[4], 3.43, xs[4], 2.28, color=AMBER, ls=(0, (4, 3)))
    ax.text(11.63, 2.75, "planned\nextension", fontsize=7.8, color=AMBER,
            style="italic", va="center")

    ax.text(0.45, 0.03,
            "Data source and filter cut-offs are recorded as To Be Provided (TBP) in the report.",
            fontsize=8.2, color=GREY, style="italic")

    fig.savefig(os.path.join(OUT, "system_architecture.png"), dpi=220,
                bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- flow chart
def flowchart():
    fig, ax = plt.subplots(figsize=(8.4, 11.0))
    ax.set_xlim(0, 8.4); ax.set_ylim(0, 11.0); ax.axis("off")

    cx = 2.55
    w, h = 3.75, 0.68
    ys = [10.45, 9.52, 8.59, 7.66, 6.73, 5.80]

    steps = [
        ("START", "single-lead ECG record"),
        ("Load signal", "sig <- .mat / .csv / .txt"),
        ("Set sampling rate", "fs = 100 Hz (as reported)"),
        ("Pass 1: low-pass filter", "Butterworth, 40 Hz, filtfilt"),
        ("Pass 2: high-pass filter", "Butterworth, 0.5 Hz, filtfilt"),
        ("Scan samples k = 2 ... N-1", "compare s[k] with its neighbours"),
    ]
    for i, (t, sub) in enumerate(steps):
        box(ax, cx, ys[i], w, h, t, [sub])

    for i in range(5):
        arrow(ax, cx, ys[i] - h / 2, cx, ys[i + 1] + h / 2)

    # single decision that mirrors the MATLAB if-statement
    dy = 4.72
    dw, dh = 4.35, 1.18
    pts = [(cx, dy + dh / 2), (cx + dw / 2, dy), (cx, dy - dh / 2), (cx - dw / 2, dy)]
    ax.add_patch(Polygon(pts, closed=True, facecolor="#FFFFFF", edgecolor=NAVY,
                         linewidth=1.2, zorder=3))
    ax.text(cx, dy + 0.20, "Local maximum and", ha="center", va="center",
            fontsize=9.4, fontweight="bold", color=NAVY, zorder=4)
    ax.text(cx, dy + 0.02, "above threshold?", ha="center", va="center",
            fontsize=9.4, fontweight="bold", color=NAVY, zorder=4)
    ax.text(cx, dy - 0.24, "s[k] > s[k-1], s[k] > s[k+1], s[k] > T",
            ha="center", va="center", fontsize=7.6, color=GREY, zorder=4)

    arrow(ax, cx, ys[5] - h / 2, cx, dy + dh / 2)

    # accepted peak
    ax_x, ax_y = 6.30, 3.83
    box(ax, ax_x, ax_y, 2.55, 0.74, "Accept R-peak", ["store sample index k"],
        fc="#EAF7F0", ec=TEAL, title_size=9.6)
    arrow(ax, cx + dw / 2, dy, ax_x - 1.28, ax_y + 0.05, color=TEAL, rad=-0.12)
    ax.text(5.28, 4.55, "yes", fontsize=8.2, color=TEAL, fontweight="bold")

    # no -> next sample (loop back to the scan box)
    ax.plot([cx - dw / 2, 0.30], [dy, dy], color=RED, lw=1.1)
    ax.plot([0.30, 0.30], [dy, ys[5]], color=RED, lw=1.1, ls=(0, (3, 2)))
    arrow(ax, 0.30, ys[5], cx - w / 2, ys[5], color=RED, lw=1.1)
    ax.text(0.19, 7.10, "no: next sample", fontsize=7.9, color=RED,
            rotation=90, va="center", ha="center")

    # after the scan
    box(ax, cx, 2.55, w, 0.68, "RR intervals", ["RR = diff(peakIdx) / fs"])
    box(ax, cx, 1.58, w, 0.68, "Heart rate", ["HR = 60 / mean(RR)  and  beats / window"])
    ax.plot([ax_x, ax_x], [ax_y - 0.37, 2.89], color=NAVY, lw=1.3)
    ax.plot([ax_x, cx], [2.89, 2.89], color=NAVY, lw=1.3)
    arrow(ax, cx, 2.21, cx, 1.92, color=NAVY)
    ax.text(4.10, 3.02, "after all samples", fontsize=7.8, color=GREY, style="italic")

    ax.text(cx, 0.92, "Then annotate the waveforms and print the BPM / RR summary.",
            ha="center", fontsize=8.6, color=GREY)

    fig.savefig(os.path.join(OUT, "processing_pipeline.png"), dpi=220,
                bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- ECG schematic
def ecg_schematic():
    fs = 1000
    t = np.arange(0, 1.8, 1 / fs)
    mu = 0.55
    r  = np.exp(-0.5 * ((t - mu) / 0.011) ** 2)
    p  = 0.10 * np.exp(-0.5 * ((t - 0.36) / 0.022) ** 2)
    q  = -0.10 * np.exp(-0.5 * ((t - 0.525) / 0.008) ** 2)
    s  = -0.16 * np.exp(-0.5 * ((t - 0.575) / 0.010) ** 2)
    tw = 0.22 * np.exp(-0.5 * ((t - 0.79) / 0.045) ** 2)
    y = p + q + r + s + tw

    fig, ax = plt.subplots(figsize=(9.2, 4.4))
    ax.plot(t, y, color=NAVY, lw=1.7, zorder=3)
    ax.plot(t + 1.0, y, color=NAVY, lw=1.7, alpha=0.30, zorder=3)
    ax.axhline(0, color=GREY, lw=0.7, alpha=0.5)
    ax.grid(True, color="#D9E2EC", lw=0.6)
    ax.set_axisbelow(True)
    ax.set_xlim(0.22, 1.75)
    ax.set_ylim(-0.34, 1.24)
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Amplitude (normalised)")
    ax.set_title("Components of a single ECG beat", fontsize=12, fontweight="bold",
                 color=NAVY, loc="left")

    ax.text(0.36, 0.15, "P", fontsize=12, fontweight="bold", color=TEAL, ha="center")
    ax.text(0.55, 1.09, "QRS", fontsize=12, fontweight="bold", color=RED, ha="center")
    ax.text(0.79, 0.27, "T", fontsize=12, fontweight="bold", color=TEAL, ha="center")

    ax.annotate("", xy=(mu, -0.28), xytext=(mu + 1.0, -0.28),
                arrowprops=dict(arrowstyle="<->", color=RED, lw=1.1))
    ax.text(mu + 0.5, -0.26, "RR interval", color=RED, fontsize=8.4,
            ha="center", va="bottom", fontweight="bold")
    ax.text(1.30, 0.60, "next beat", color=GREY, fontsize=8.0, alpha=0.85)

    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "ecg_waveform.png"), dpi=220,
                bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    architecture()
    flowchart()
    ecg_schematic()
    for f in ["system_architecture.png", "processing_pipeline.png", "ecg_waveform.png"]:
        p = os.path.join(OUT, f)
        print(f"{f}: {os.path.getsize(p) // 1024} KB")
