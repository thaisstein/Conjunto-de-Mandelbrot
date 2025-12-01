import numpy as np
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.axes import Axes
import os

WIDTH, HEIGHT = 800, 800
X_MIN, X_MAX = -2.5, 1.5
Y_MIN, Y_MAX = -2, 2
MAX_ITER = 100
ESCAPE_RADII = [2, 3]
OUTPUT_DIR = "multibrot_results"


def generate_mandelbrot_set(
    width: int,
    height: int,
    xmin: float,
    xmax: float,
    ymin: float,
    ymax: float,
    maxiter: int,
    escape_radius: float,
) -> np.ndarray:
    """
    Gera a matriz de iterações para o conjunto de Mandelbrot usando vetorização NumPy.

    Args:
        width: Largura da imagem em pixels.
        height: Altura da imagem em pixels.
        xmin, xmax: Limites do eixo real (horizontal).
        ymin, ymax: Limites do eixo imaginário (vertical).
        maxiter: Número máximo de iterações.
        escape_radius: Raio que define a condição de divergência.

    Returns:
        Uma matriz 2D (np.ndarray) onde cada valor é o número de iterações
        que o ponto correspondente levou para escapar.
    """
    real = np.linspace(xmin, xmax, width)
    imag = np.linspace(ymin, ymax, height)
    c = real[:, np.newaxis] + 1j * imag[np.newaxis, :]
    z = np.zeros_like(c, dtype=np.complex128)
    iterations = np.zeros(c.shape, dtype=int)
    for i in range(maxiter):
        not_escaped = np.abs(z) <= escape_radius
        if not not_escaped.any():
            break
        z[not_escaped] = z[not_escaped] ** 2 + c[not_escaped]
        iterations[not_escaped] += 1
    return iterations


def plot_fractal(ax: Axes, data: np.ndarray, title: str, extent: list[float]) -> Figure:
    """
    Plota os dados do fractal em um objeto de eixos (Axes) do Matplotlib.

    Args:
        ax: O eixo do Matplotlib onde o gráfico será desenhado.
        data: A matriz 2D de iterações gerada.
        title: O título do gráfico.
        extent: Os limites [xmin, xmax, ymin, ymax] para os eixos do gráfico.

    Returns:
        A figura (Figure) do Matplotlib contendo o gráfico.
    """
    img = ax.imshow(data.T, cmap="inferno", extent=extent, origin="lower")
    ax.set_title(title, fontsize=14)
    ax.set_xlabel("Re")
    ax.set_ylabel("Im")
    return img


def main() -> None:
    """
    Função principal que orquestra a geração e a plotagem dos fractais.
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    num_plots = len(ESCAPE_RADII)
    fig, axs = plt.subplots(1, num_plots, figsize=(10 * num_plots, 10))
    if num_plots == 1:
        axs = [axs]
    fig.suptitle(
        "Comparação do Conjunto de Mandelbrot com Diferentes Raios de Escape",
        fontsize=20,
    )
    for i, radius in enumerate(ESCAPE_RADII):
        print(f"Gerando fractal para raio de escape = {radius}...")
        mandelbrot_data = generate_mandelbrot_set(
            WIDTH, HEIGHT, X_MIN, X_MAX, Y_MIN, Y_MAX, MAX_ITER, radius
        )
        ax = axs[i]
        img = plot_fractal(
            ax,
            mandelbrot_data,
            f"Raio de Escape = {radius}",
            [X_MIN, X_MAX, Y_MIN, Y_MAX],
        )
        fig.colorbar(img, ax=ax)
    output_path = os.path.join(OUTPUT_DIR, "mandelbrot_multiplot_comparativo.png")
    plt.savefig(output_path)
    plt.close(fig)  
    
if __name__ == "__main__":
    main()
