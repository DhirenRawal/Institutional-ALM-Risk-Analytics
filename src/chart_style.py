import matplotlib.pyplot as plt

def apply_style():
    plt.rcParams.update({
        "figure.figsize": (10,5.8),
        "figure.dpi": 140,
        "axes.titlesize": 15,
        "axes.titleweight": "bold",
        "axes.labelsize": 11,
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
        "legend.fontsize": 10,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.alpha": 0.25,
        "grid.linestyle": "--"
    })

def percent_formatter(x,pos):
    return f"{x*100:.1f}%"

def number_millions_formatter(x,pos):
    return f"{x/1_000_000:.1f}M"
