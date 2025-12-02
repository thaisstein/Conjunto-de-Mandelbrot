import numpy as np
import matplotlib.pyplot as plt
import os
import time
from typing import List, Tuple

WIDTH, HEIGHT = 800, 800
X_MIN, X_MAX = -2.0, 1.0
Y_MIN, Y_MAX = -1.5, 1.5
MAX_ITER = 100
ESCAPE_RADIUS = 2.0

Z0_VALUES: List[Tuple[float, float]] = [
    (0.5, 0.5),
    (0.5, 0.75),
    (0.75, 0.5),
    (0.75, 0.75)
]

OUTPUT_DIR = "mandelbrot_results"

def generate_mandelbrot_variant(
    width: int,
    height: int,
    xmin: float,
    xmax: float,
    ymin: float,
    ymax: float,
    maxiter: int,
    escape_radius: float,
    z0: complex,
) -> np.ndarray:
    """
    Generates the iteration matrix for a Mandelbrot set variant,
    starting the sequence with a custom 'z0'.

    Args:
        width: Image width in pixels.
        height: Image height in pixels.
        xmin, xmax: Limits of the real axis.
        ymin, ymax: Limits of the imaginary axis.
        maxiter: Maximum number of iterations.
        escape_radius: Radius defining the divergence condition.
        z0: The initial complex value (z_initial) for the sequence.

    Returns:
        A 2D array (np.ndarray) with the number of iterations for each point.
    """
    real = np.linspace(xmin, xmax, width)
    imag = np.linspace(ymin, ymax, height)
    c = real[:, np.newaxis] + 1j * imag[np.newaxis, :]
    z = np.full(c.shape, z0, dtype=np.complex128)
    iterations = np.zeros(c.shape, dtype=int)

    for i in range(maxiter):
        not_escaped = np.abs(z) <= escape_radius
        if not not_escaped.any():
            break
        z[not_escaped] = z[not_escaped] ** 2 + c[not_escaped]
        iterations[not_escaped] += 1

    return iterations


def plot_fractal_on_ax(ax, data: np.ndarray, title: str, extent: list[float]):
    """
    Plots the fractal data on a given Matplotlib Axes object.

    Args:
        ax: The Matplotlib Axes to plot on.
        data: The 2D iteration matrix.
        title: The title for the subplot.
        extent: The [xmin, xmax, ymin, ymax] limits for the axes.
    """
    img = ax.imshow(data.T, cmap="inferno", extent=extent, origin="lower")
    ax.set_title(title, fontsize=14)
    ax.set_xlabel("Re(c)")
    ax.set_ylabel("Im(c)")
    return img


def plot_and_save_single_fractal(
    data: np.ndarray, title: str, extent: list[float], filepath: str
) -> None:
    """
    Plots a single fractal image and saves it to a file.

    Args:
        data: The 2D iteration matrix.
        title: The title for the plot.
        extent: The [xmin, xmax, ymin, ymax] limits for the axes.
        filepath: The path to save the image file.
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
    Main function that orchestrates the generation and plotting of the fractals.
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    fig, axs = plt.subplots(2, 2, figsize=(16, 16))
    fig.suptitle("Mandelbrot Set Variants for Different $z_0$ Values", fontsize=20)
    axs = axs.flatten()
    for i, (re, im) in enumerate(Z0_VALUES):
        if i >= len(axs):
            break
        z0 = complex(re, im)
        start_time = time.time()

        mandelbrot_data = generate_mandelbrot_variant(
            WIDTH, HEIGHT, X_MIN, X_MAX, Y_MIN, Y_MAX, MAX_ITER, ESCAPE_RADIUS, z0
        )

        end_time = time.time()
        duration = end_time - start_time
        individual_title = f"Mandelbrot Variant for $z_0 = {re} + {im}i$\n(Processing time: {duration:.2f}s)"
        individual_filename = f"mandelbrot_z0={re}_{im}i.png"
        individual_filepath = os.path.join(OUTPUT_DIR, individual_filename)
        plot_and_save_single_fractal(
            mandelbrot_data, individual_title, [X_MIN, X_MAX, Y_MIN, Y_MAX], individual_filepath
        )
        comparison_title = f"$z_0 = {re} + {im}i$\n({duration:.2f}s)"
        ax = axs[i]
        img = plot_fractal_on_ax(
            ax, mandelbrot_data, comparison_title, [X_MIN, X_MAX, Y_MIN, Y_MAX]
        )
        fig.colorbar(img, ax=ax, label="Iterations")

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    output_path = os.path.join(OUTPUT_DIR, "mandelbrot_z0_comparison.png")
    plt.savefig(output_path)
    plt.close(fig)

if __name__ == "__main__":
    main()