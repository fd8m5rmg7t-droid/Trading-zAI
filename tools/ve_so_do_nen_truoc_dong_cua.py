#!/usr/bin/env python3
"""Cách hiểu ý tưởng (chờ duyệt): dùng thêm cây nến LIỀN TRƯỚC nến đóng cửa ngày hôm qua để bắt đầu tìm xu hướng.
Ra examples/46-nen-truoc-nen-dong-cua.png"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from ve_so_do_xu_huong import frame, candle, note, result, level, GR, RD, PU


def panel(ax, up):
    t = "A. Nến đóng cửa hôm qua đóng CAO HƠN nến liền trước" if up else "B. Nến đóng cửa hôm qua đóng THẤP HƠN nến liền trước"
    frame(ax, t); ax.set_ylim(92, 122); ax.set_xlim(-1, 12)
    if up:
        candle(ax, 2, 104, 107, 108.5, 101.5); candle(ax, 3.2, 107, 111, 112.5, 106)
        level(ax, 101.5, 2, 9, "Đáy 1 = điểm THẤP NHẤT\nnến liền trước", col=GR)
        level(ax, 112.5, 3.2, 9, "Đỉnh 1 = râu nến đóng cửa", col=RD)
        note(ax, 2, 101.5, "nến liền trước", dx=-2.5, dy=-6, col=PU)
        note(ax, 3.2, 111, "nến đóng cửa hôm qua\n(đóng cao hơn nến trước)", dx=.8, dy=6, col=PU)
        result(ax, "Đầu ngày đã có sẵn Đáy 1 + Đỉnh 1 ?", "#757575")
    else:
        candle(ax, 2, 112, 109, 114.5, 108); candle(ax, 3.2, 109, 105, 110, 103.5)
        level(ax, 114.5, 2, 9, "Đỉnh 1 = điểm CAO NHẤT\nnến liền trước", col=RD)
        level(ax, 103.5, 3.2, 9, "Đáy 1 = râu nến đóng cửa", col=GR)
        note(ax, 2, 114.5, "nến liền trước", dx=-2.5, dy=4, col=PU)
        note(ax, 3.2, 105, "nến đóng cửa hôm qua\n(đóng thấp hơn nến trước)", dx=.8, dy=-8, col=PU)
        result(ax, "Đầu ngày đã có sẵn Đỉnh 1 + Đáy 1 ?", "#757575")
    ax.axvline(3.8, color="#999", ls=":"); ax.text(3.9, 121, "bắt đầu ngày mới →", fontsize=9, color="#666", va="top")


fig, axs = plt.subplots(1, 2, figsize=(22, 9))
panel(axs[0], True); panel(axs[1], False)
fig.suptitle("Ý tưởng: dùng thêm nến LIỀN TRƯỚC nến đóng cửa hôm qua – cách mình hiểu, CHỜ BẠN DUYỆT", fontsize=14, fontweight="bold")
plt.tight_layout(rect=(0, 0, 1, .93)); plt.savefig("examples/46-nen-truoc-nen-dong-cua.png", dpi=75); print("ok")
