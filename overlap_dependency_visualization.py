from turtle import st
from matplotlib import pyplot as plt
from ferson_util import compute_max_overlap
import numpy as np
from instances import generateinstance, create_intervals, log_pareto, lomax, st_petersburg
import matplotlib

number = 25
quotient = 1.4
factor = 100
shapes = [1]
repeats = 100

radiidist = st_petersburg
radiiargs = {}
add_shape = True
centerdist = np.random.uniform
centerargs = {"low": 0, "high": 1}

np.random.seed(100)

results = {}
for shape in shapes:
    results[shape] = [[],[]]
    for i in range(number):
        n = int(factor * quotient**i)
        omegas = []
        for _ in range(repeats):
            if add_shape:
                radiikwargs = {"shape": shape}
            else:
                radiikwargs = {}
            radiikwargs.update(radiiargs)
            centerkwargs = centerargs.copy()
            centers, radii = generateinstance(
                n,
                radiidist=radiidist,
                radiikwargs=radiikwargs,
                centerdist=centerdist,
                centerkwargs=centerkwargs,
            )
            intervals = create_intervals(centers, radii, n)
            omegas.append(compute_max_overlap(intervals))
        print(
            f"Shape: {shape}, n: {n}, Median Overlap: {np.median(omegas):2f}, Mean Overlap: {np.mean(omegas):2f}, Std: {np.std(omegas):2f}, Max: {np.max(omegas)}, Min: {np.min(omegas)}"
        )
        results[shape][0].append(np.mean(omegas))
        results[shape][1].append(np.median(omegas))


matplotlib.use("pgf")
# Plotting the results
plt.figure(figsize=(6, 3.5))
plt.rcParams.update({
	"pgf.texsystem": "lualatex",
    "text.usetex": True,          # používej externí LaTeX
    "font.family": "serif",
    "pgf.rcfonts": False,       # základní rodina (ignorováno, pokud definuješ v preambuli)
    "pgf.preamble": r"""
        \usepackage{fontspec}   % potřebné pro OpenType fonty
        \setmainfont{Fira Sans}
        \usepackage{unicode-math}
%\usepackage{unicode-math}
\unimathsetup{math-style=ISO, bold-style=ISO, mathrm=sym}
%\setmathfont{Fira Math}
\usepackage{firamath-otf}
    """
})
for shape, results_for_shape in results.items():
    plt.plot(range(number), results_for_shape[0], marker="o", label=f"Mean Shape: {shape}")
    plt.plot(range(number), results_for_shape[1], marker="x", label=f"Median Shape: {shape}")
    #plt.plot(
    #    range(number),
    #    [None] + [12 + 2 / 5 * n * log(n) for n in range(1, number)],
    #    marker="o",
    #    label=r"$O(n \log n)$",
    #)
plt.title(rf"Mean $\omega$ vs. $n$ for Different Shapes, {repeats} Repetitions")
plt.xlabel("$n$")
plt.ylabel(r"Mean $\omega$")
plt.xticks(range(number), [int(factor * quotient**i) for i in range(number)],
           rotation=45)
plt.legend()
plt.savefig("visu.pdf",backend="pgf")