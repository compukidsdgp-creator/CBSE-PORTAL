"""House style for Blogger article diagrams (blog-img/<slug>-<n>.png).

    from tools.blog_fig_style import fig, save, NAVY, GOLD, CYAN, WHITE, MUTED, RED, GREEN
    f, a = fig()            # 12 x 6.6 in at 100 dpi, navy background, axes off
    ... draw with matplotlib (labels ≥ 14 pt, lw ≥ 2) ...
    save(f, "blog-img/my-article-1.png")    # adds the cbsemock.org.in tag, keeps it ≤ 1400 px wide
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY, GOLD, CYAN, WHITE, MUTED, RED, GREEN = "#0b1730", "#f2c14e", "#4fd1ff", "#e8eefc", "#8fa3c7", "#ff6b6b", "#9be38b"


def fig(w=12, h=6.6, ncols=1):
    f, ax = plt.subplots(1, ncols, figsize=(w, h), dpi=100)
    f.patch.set_facecolor(NAVY)
    for a in (ax if ncols > 1 else [ax]):
        a.set_facecolor(NAVY)
        a.axis("off")
    return f, ax


def save(f, path):
    f.text(0.985, 0.02, "cbsemock.org.in", color=MUTED, ha="right", fontsize=13, fontweight="bold")
    f.savefig(path, facecolor=NAVY, bbox_inches="tight", pad_inches=0.25)
    plt.close(f)
