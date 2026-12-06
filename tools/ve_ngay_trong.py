#!/usr/bin/env python3
"""Vẽ BIỂU ĐỒ TRỐNG của một ngày giao dịch (M15) để NGƯỜI DÙNG tự đánh dấu xu hướng, đỉnh/đáy.
Không vẽ gì của bộ máy (không đỉnh/đáy, không POI/FVG) để không làm người dùng bị ảnh hưởng.
Có: ngày hôm trước (mờ, để làm bối cảnh), nến được đánh số, các mốc nến ngày (cao/thấp/đóng hôm qua và hôm kia).

Cách dùng: python3 tools/ve_ngay_trong.py nen_M1.csv thu_muc_ra [--ngay 2026-03-04 | --ngau-nhien 1 --seed 7]
"""
import os, sys, argparse, random
sys.path.insert(0, os.path.dirname(__file__))
import smc_engine as eng
import backtest as bt
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["font.family"] = "DejaVu Sans"


def ve(bars, st, k, path):
    a0, a, b = st[k - 1], st[k], st[k + 1]                 # a0..a = hôm qua (mờ), a..b = ngày cần đánh dấu
    fig, ax = plt.subplots(figsize=(max(16, (b - a0) * 0.12 + 4), 10))
    for i in range(a0, b):
        x = bars[i]; c = "#26a69a" if x.c >= x.o else "#ef5350"; al = .35 if i < a else 1
        ax.plot([i, i], [x.l, x.h], color="#333", lw=.9, zorder=3, alpha=al)
        ax.add_patch(plt.Rectangle((i - .35, min(x.o, x.c)), .7, max(abs(x.c - x.o), .01), facecolor=c,
                                   edgecolor="#333", lw=.4, zorder=4, alpha=al))
    lo = min(bars[i].l for i in range(a0, b)); hi = max(bars[i].h for i in range(a0, b)); rg = hi - lo
    for i in range(a, b):
        ax.text(i, lo - rg * .03, str(i - a + 1), fontsize=7, ha="center", va="top", rotation=90, color="#1565c0", fontweight="bold")
    ax.axvline(a - .5, color="#333", lw=1.2, ls="--")
    ax.text(a - .3, hi + rg * .03, "bắt đầu ngày", fontsize=9, fontweight="bold")
    # mốc nến ngày: hôm qua (Q) và hôm kia (K)
    ngay = lambda s, e: (max(bars[i].h for i in range(s, e)), min(bars[i].l for i in range(s, e)), bars[e - 1].c)
    hq, lq, cq = ngay(a0, a)
    txt = [f"Hôm qua: cao {hq:.2f}  thấp {lq:.2f}  đóng {cq:.2f}"]
    if k >= 2:
        hk, lk, _ = ngay(st[k - 2], a0)
        loc = "TĂNG (chỉ BUY)" if cq > hk else ("GIẢM (chỉ SELL)" if cq < lk else "SIDEWAY (không giao dịch)")
        txt.insert(0, f"Hôm kia: cao {hk:.2f}  thấp {lk:.2f}")
        txt.append(f"Lọc nến ngày: {loc}")
        for y, lab in [(hk, "cao hôm kia"), (lk, "thấp hôm kia")]:
            if not lo - rg * .05 <= y <= hi + rg * .05:
                continue                                    # mốc ở xa thì chỉ ghi trong khung chữ, không kéo giãn trục giá
            ax.plot([a0, b], [y, y], color="#9e9e9e", ls=":", lw=1)
            ax.text(b + .5, y, lab, color="#757575", fontsize=8, va="center")
    ax.text(.005, .99, "\n".join(txt), transform=ax.transAxes, va="top", fontsize=9.5,
            bbox=dict(facecolor="white", edgecolor="#bbb"))
    step = 4; ticks = list(range(a0, b, step))
    ax.set_xticks(ticks); ax.set_xticklabels([bars[i].t[5:].replace(" ", "\n") for i in ticks], fontsize=7)
    ax.set_ylim(lo - rg * .1, hi + rg * .07); ax.set_xlim(a0 - 1, b + 8); ax.grid(alpha=.2)
    ax.set_title(f"XAUUSD M15 – ngày giao dịch {bars[a].t[:10]} (phần mờ = hôm trước, số xanh = số thứ tự nến trong ngày)",
                 loc="left", fontsize=12, fontweight="bold")
    plt.tight_layout(); plt.savefig(path, dpi=100); plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("nen"); ap.add_argument("out")
    ap.add_argument("--ngay"); ap.add_argument("--ngau-nhien", type=int, default=1); ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    bars = bt.resample([eng.Bar(b.t[:16], b.o, b.h, b.l, b.c) for b in eng.load_csv(a.nen)], 15)
    st = bt.day_starts(bars) + [len(bars)]
    hop_le = [k for k in range(2, len(st) - 1) if st[k + 1] - st[k] >= 40]
    if a.ngay:
        chon = [k for k in hop_le if bars[st[k]].t[:10] >= a.ngay][:1]
    else:
        chon = sorted(random.Random(a.seed).sample(hop_le, a.ngau_nhien))
    for k in chon:
        p = os.path.join(a.out, f"ngay-{bars[st[k]].t[:10]}.png"); ve(bars, st, k, p); print(p)


if __name__ == "__main__":
    main()
