import numpy as np
import matplotlib.pyplot as plt
import os
import time
import math
from typing import List


WIDTH, HEIGHT = 800, 800
X_MIN, X_MAX = -2.0, 2.0
Y_MIN, Y_MAX = -2.0, 2.0
MAX_ITER = 100
ESCAPE_RADIUS = 2.0
EXPONENTS: List[int] = [2, 3, 4, 5]
OUTPUT_DIR = "multibrot_results"


def generate_multibrot_set(
    width: int,
    height: int,
    xmin: float,
    xmax: float,
    ymin: float,
    ymax: float,
    maxiter: int,
    escape_radius: float,
    exponent: int,
) -> np.ndarray:
    """
    Generates the iteration matrix for a Multibrot set (z = z^p + c)
    using NumPy vectorization.

    Args:
        width: Image width in pixels.
        height: Image height in pixels.
        xmin, xmax: Limits of the real axis.
        ymin, ymax: Limits of the imaginary axis.
        maxiter: Maximum number of iterations.
        escape_radius: Radius defining the divergence condition.
        exponent: The power 'p' in the formula z -> z^p + c.

    Returns:
        A 2D array with the iteration count for each point.
    """
    real = np.linspace(xmin, xmax, width)
    imag = np.linspace(ymin, ymax, height)
    c = real[:, np.newaxis] + 1j * imag[np.newaxis, :]
    z = np.zeros_like(c, dtype=np.complex128)
    iterations = np.zeros(c.shape, dtype=int)

    for i in range(maxiter):
        m = np.abs(z) < escape_radius
        if not m.any():
            break 
        z[m] = z[m] ** exponent + c[m]
        iterations[m] = i + 1

    return iterations


def plot_fractal_on_ax(ax, data: np.ndarray, title: str, extent: list[float]):
    """
    Plots the fractal data on a given Matplotlib Axes object.
    """
    img = ax.imshow(data.T, cmap="inferno", extent=extent, origin="lower")
    ax.set_title(title, fontsize=14)
    ax.set_xlabel("Re(c)")
    ax.set_ylabel("Im(c)")
    return img


def main() -> None:
    """
    Orchestrates the generation and plotting of Multibrot sets for different exponents.
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    num_exponents = len(EXPONENTS)
    if num_exponents == 0:
        return

    # Dynamically determine grid size.
    cols = int(math.ceil(math.sqrt(num_exponents)))
    rows = int(math.ceil(num_exponents / cols))
    fig, axs = plt.subplots(rows, cols, figsize=(7 * cols, 7 * rows))
    fig.suptitle("Multibrot Set Comparison for Different Exponents (p)", fontsize=20)
    axs = axs.flatten()

    for i, p in enumerate(EXPONENTS):
        start_time = time.time()

        multibrot_data = generate_multibrot_set(
            WIDTH, HEIGHT, X_MIN, X_MAX, Y_MIN, Y_MAX, MAX_ITER, ESCAPE_RADIUS, p
        )
        duration = time.time() - start_time
        ax = axs[i]
        title = f"Exponent p = {p}"
        img = plot_fractal_on_ax(
            ax, multibrot_data, title, [X_MIN, X_MAX, Y_MIN, Y_MAX]
        )
        fig.colorbar(img, ax=ax, label="Iterations")

    for j in range(num_exponents, len(axs)):
        axs[j].axis('off')
    plt.tight_layout(rect=[0, 0, 1, 0.97])
    output_path = os.path.join(OUTPUT_DIR, "multibrot_comparison.png")
    plt.savefig(output_path)
    plt.close(fig)


if __name__ == "__main__":
    main()
