import numpy as np
import matplotlib.pyplot as plt
import os
import time
import math
from typing import List, Tuple


WIDTH, HEIGHT = 800, 800
X_MIN, X_MAX = -2.0, 2.0
Y_MIN, Y_MAX = -2.0, 2.0
MAX_ITER = 100
ESCAPE_RADIUS = 2.0

C_VALUES: List[Tuple[float, float]] = [
    (0.285, 0),
    (0.285, 0.01),
    (-0.835, -0.232),
    (-0.8, 0.156),
    (-0.70176, -0.3842),
    (-0.7269, 0.1889)
]

OUTPUT_DIR = "julia_results"

def generate_julia_set(
    width: int,
    height: int,
    xmin: float,
    xmax: float,
    ymin: float,
    ymax: float,
    maxiter: int,
    escape_radius: float,
    c: complex,
) -> np.ndarray:
    """
    Generates the iteration matrix for the Julia set using NumPy vectorization.

    Args:
        width: Image width in pixels.
        height: Image height in pixels.
        xmin, xmax: Limits of the real axis.
        ymin, ymax: Limits of the imaginary axis.
        maxiter: Maximum number of iterations.
        escape_radius: Radius defining the divergence condition.
        c: The complex constant defining the specific Julia set.

    Returns:
        A 2D array (np.ndarray) with the iteration count for each point.
    """
    real = np.linspace(xmin, xmax, width)
    imag = np.linspace(ymin, ymax, height)
    z = real[:, np.newaxis] + 1j * imag[np.newaxis, :]

    iterations = np.zeros(z.shape, dtype=int)

    for i in range(maxiter):
        not_escaped = np.abs(z) <= escape_radius
        if not not_escaped.any():
            break
        z[not_escaped] = z[not_escaped] ** 2 + c
        iterations[not_escaped] += 1
    return iterations


def plot_fractal_on_ax(ax, data: np.ndarray, title: str, extent: list[float]):
    """
    Plots the fractal data on a given Matplotlib Axes object.
    """
    img = ax.imshow(data.T, cmap="inferno", extent=extent, origin="lower")
    ax.set_title(title, fontsize=12)
    ax.set_xlabel("Re($z_0$)")
    ax.set_ylabel("Im($z_0$)")
    return img


def plot_and_save_single_fractal(
    data: np.ndarray, title: str, extent: list[float], filepath: str
) -> None:
    """
    Plots a single fractal and saves it to a file.
    """
    plt.figure(figsize=(12, 10))
    ax = plt.gca()
    img = plot_fractal_on_ax(ax, data, title, extent)
    plt.colorbar(img, ax=ax, label="Iterations")
    plt.tight_layout()
    plt.savefig(filepath)
    plt.close()

def main() -> None:
    """
    Orchestrates the generation of both individual and a composite grid image
    for the specified Julia sets.
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    num_images = len(C_VALUES)
    if num_images == 0:
        return

    cols = int(math.ceil(math.sqrt(num_images)))
    rows = int(math.ceil(num_images / cols))
    fig, axs = plt.subplots(rows, cols, figsize=(6 * cols, 6 * rows))
    fig.suptitle("Julia Set Comparison for Different 'c' Values", fontsize=20)
    axs = axs.flatten()

    for i, (re, im) in enumerate(C_VALUES):
        c = complex(re, im)
        start_time = time.time()
        julia_data = generate_julia_set(
            WIDTH, HEIGHT, X_MIN, X_MAX, Y_MIN, Y_MAX, MAX_ITER, ESCAPE_RADIUS, c
        )
        duration = time.time() - start_time

        individual_title = f"Julia Set for $c = {re} + {im}i$\n(Processing time: {duration:.2f}s)"
        filename = f"julia_c={re}_{im}.png"
        filepath = os.path.join(OUTPUT_DIR, filename)
        plot_and_save_single_fractal(
            julia_data, individual_title, [X_MIN, X_MAX, Y_MIN, Y_MAX], filepath
        )

        comparison_title = f"$c = {re} + {im}i$\n({duration:.2f}s)"
        ax = axs[i]
        img = plot_fractal_on_ax(
            ax, julia_data, comparison_title, [X_MIN, X_MAX, Y_MIN, Y_MAX]
        )
        fig.colorbar(img, ax=ax, label="Iterations")

    for j in range(num_images, len(axs)):
        axs[j].axis('off')

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    comparison_path = os.path.join(OUTPUT_DIR, "julia_comparison.png")
    plt.savefig(comparison_path)
    plt.close(fig)

if __name__ == "__main__":
    main()