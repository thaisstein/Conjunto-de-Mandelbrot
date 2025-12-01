import numpy as np
import matplotlib.pyplot as plt
import os
from typing import List, Tuple

WIDTH, HEIGHT = 800, 800
X_MIN, X_MAX = -2.0, 2.0
Y_MIN, Y_MAX = -2.0, 2.0
MAX_ITER = 100
ESCAPE_RADIUS = 2.0
C_VALUES: List[Tuple[float, float]] = [
    (0.285, 0),
    (0.285, 0.01),
    (-0.835, -0.232)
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
    Gera a matriz de iterações para o conjunto de Julia usando vetorização NumPy.

    Args:
        width: Largura da imagem em pixels.
        height: Altura da imagem em pixels.
        xmin, xmax: Limites do eixo real.
        ymin, ymax: Limites do eixo imaginário.
        maxiter: Número máximo de iterações.
        escape_radius: Raio que define a condição de divergência.
        c: A constante complexa que define o conjunto de Julia específico.

    Returns:
        Uma matriz 2D (np.ndarray) com o número de iterações para cada ponto.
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


def plot_and_save_fractal(
    data: np.ndarray, title: str, extent: list[float], filepath: str
) -> None:
    """
    Plota os dados do fractal e salva a imagem em um arquivo.

    Args:
        data: A matriz 2D de iterações.
        title: O título do gráfico.
        extent: Os limites [xmin, xmax, ymin, ymax] para os eixos.
        filepath: O caminho completo do arquivo para salvar a imagem.
    """
    plt.figure(figsize=(10, 10))
    plt.imshow(data.T, cmap="inferno", extent=extent, origin="lower")
    plt.colorbar(label="Iterações")
    plt.title(title, fontsize=16)
    plt.xlabel("Re($z_0$)")
    plt.ylabel("Im($z_0$)")
    plt.savefig(filepath)
    plt.close()

def main() -> None:
    """
    Função principal que orquestra a geração e salvamento dos fractais de Julia.
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for re, im in C_VALUES:
        c = complex(re, im)
        print(f"\nGerando Conjunto de Julia para c = {c}...")
        julia_data = generate_julia_set(
            WIDTH, HEIGHT, X_MIN, X_MAX, Y_MIN, Y_MAX, MAX_ITER, ESCAPE_RADIUS, c
        )
        title = f"Conjunto de Julia para $c = {re} + {im}i$"
        filename = f"julia_c={re}_{im}.png"
        filepath = os.path.join(OUTPUT_DIR, filename)
        plot_and_save_fractal(
            julia_data, title, [X_MIN, X_MAX, Y_MIN, Y_MAX], filepath
        )

if __name__ == "__main__":
    main()