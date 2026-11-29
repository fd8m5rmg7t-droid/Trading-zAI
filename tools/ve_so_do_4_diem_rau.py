#!/usr/bin/env python3
"""Tất cả trường hợp 4 điểm râu của 2 nến cuối hôm qua (nến liền trước P + nến đóng cửa C), thứ tự xem ở khung nhỏ.
Hàng = thứ tự đỉnh/đáy bên trong mỗi nến; cột = đỉnh/đáy nến C so với nến P. Ra examples/47-4-diem-rau-tat-ca-truong-hop.png"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams["font.family"] = "DejaVu Sans"

ROWS = [("LH", "LH"), ("HL", "HL"), ("LH", "HL"), ("HL", "LH")]
COLS = [(114, 104, "đỉnh C CAO hơn, đáy C CAO hơn"), (107, 96, "đỉnh C THẤP hơn, đáy C THẤP hơn"),
        (114, 96, "đỉnh C CAO hơn, đáy C THẤP hơn\n(C trùm P)"), (107, 104, "đỉnh C THẤP hơn, đáy C CAO hơn\n(C nằm trong P)")]
TEN = {"LH": "đáy → đỉnh", "HL": "đỉnh → đáy"}
PH, PL = 110, 100


def candle(ax, x, hi, lo, order):
    rg = hi - lo
    o, c = (lo + .3 * rg, hi - .3 * rg) if order == "LH" else (hi - .3 * rg, lo + .3 * rg)
    col = "#26a69a" if c > o else "#ef5350"
    ax.plot([x, x], [lo, hi], color=col, lw=2, zorder=2)
    ax.add_patch(plt.Rectangle((x - .25, min(o, c)), .5, abs(c - o), color=col, alpha=.85, zorder=3))
    return [(x - .25, lo if order == "LH" else hi, "đáy" if order == "LH" else "đỉnh"),
            (x + .25, hi if order == "LH" else lo, "đỉnh" if order == "LH" else "đáy")]


fig, axs = plt.subplots(4, 4, figsize=(26, 24))
for r, (po, co) in enumerate(ROWS):
    for c, (CH, CL, cname) in enumerate(COLS):
        ax = axs[r][c]
        pts = candle(ax, 2, PH, PL, po) + candle(ax, 4, CH, CL, co)
        ax.plot([p[0] for p in pts], [p[1] for p in pts], color="#1e88e5", lw=2.5, zorder=4)
        for k, (x, y, kind) in enumerate(pts, 1):
            up = kind == "đỉnh"
            ax.text(x, y + (1 if up else -1), str(k), fontsize=12, fontweight="bold", color="#0d47a1", ha="center",
                    va="bottom" if up else "top")
        kinds = [p[2] for p in pts]
        xen_ke = all(kinds[i] != kinds[i + 1] for i in range(3))
        hh, hl = CH > PH, CL > PL
        if po == co == "LH" and hh and hl:
            v, col = "TĂNG (hình A)", "#2e7d32"
        elif po == co == "HL" and not hh and not hl:
            v, col = "GIẢM (hình B)", "#c62828"
        else:
            v, col = "?  (bạn quyết định)", "#757575"
        ax.text(.5, .03, v + ("" if xen_ke else "\nđỉnh/đáy KHÔNG xen kẽ"), transform=ax.transAxes, ha="center", va="bottom",
                fontsize=11, fontweight="bold", color="white", bbox=dict(facecolor=col, edgecolor="none", boxstyle="round,pad=0.4"))
        ax.text(2, 120.5, "nến trước\n(P)", ha="center", fontsize=9, color="#555", va="top")
        ax.text(4, 120.5, "nến đóng\ncửa (C)", ha="center", fontsize=9, color="#555", va="top")
        ax.set_title(f"{r * 4 + c + 1}. P: {TEN[po]} | C: {TEN[co]}\n{cname}", loc="left", fontsize=10.5, fontweight="bold")
        ax.set_xlim(.8, 5.2); ax.set_ylim(86, 121); ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values():
            s.set_color("#ddd")
fig.suptitle("4 điểm râu của 2 nến cuối hôm qua – TẤT CẢ trường hợp (đường xanh = đường giá xem ở khung nhỏ, số = thứ tự)",
             fontsize=16, fontweight="bold")
plt.tight_layout(rect=(0, 0, 1, .965)); plt.savefig("examples/47-4-diem-rau-tat-ca-truong-hop.png", dpi=65); print("ok")
