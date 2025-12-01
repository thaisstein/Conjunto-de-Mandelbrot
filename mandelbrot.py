import numpy as np
import matplotlib.pyplot as plt
import os
from typing import List, Tuple

WIDTH, HEIGHT = 800, 800
X_MIN, X_MAX = -2.5, 1.5
Y_MIN, Y_MAX = -2, 2
MAX_ITER = 100
ESCAPE_RADIUS = 2.0
Z0_VALUES: List[Tuple[float, float]] = [(0.5, 0.5), (0.75, 0.75)]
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
    Gera a matriz de iterações para uma variante do conjunto de Mandelbrot,
    iniciando a sequência com um 'z0' customizado.

    Args:
        width: Largura da imagem em pixels.
        height: Altura da imagem em pixels.
        xmin, xmax: Limites do eixo real.
        ymin, ymax: Limites do eixo imaginário.
        maxiter: Número máximo de iterações.
        escape_radius: Raio que define a condição de divergência.
        z0: O valor inicial complexo (z_inicial) para a sequência.

    Returns:
        Uma matriz 2D (np.ndarray) com o número de iterações para cada ponto.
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
    plt.xlabel("Re")
    plt.ylabel("Im")
    plt.savefig(filepath)
    plt.close() 
    print(f"Imagem salva em: {filepath}")


def main() -> None:
    """
    Função principal que orquestra a geração e salvamento dos fractais.
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for re, im in Z0_VALUES:
        z0 = complex(re, im)
        print(f"\nGerando fractal para z0 = {z0}...")
        mandelbrot_data = generate_mandelbrot_variant(
            WIDTH, HEIGHT, X_MIN, X_MAX, Y_MIN, Y_MAX, MAX_ITER, ESCAPE_RADIUS, z0
        )
        title = f"Variante de Mandelbrot para $z_0 = {re} + {im}i$"
        filename = f"mandelbrot_z0={re}_{im}.png"
        filepath = os.path.join(OUTPUT_DIR, filename)
        plot_and_save_fractal(
            mandelbrot_data, title, [X_MIN, X_MAX, Y_MIN, Y_MAX], filepath
        )
        
if __name__ == "__main__":
    main()