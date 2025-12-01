import numpy as np
import matplotlib.pyplot as plt
import os

results_dir = "mandelbrot_results"
if not os.path.exists(results_dir):
    os.makedirs(results_dir)

for re in [0.5, 0.75]:
    for im in [0.5, 0.75]:

        z0 = complex(re, im)
        
        def mandelbrot(c, maxiter):
            z = z0
            n = 0
            while abs(z) <= 2 and n < maxiter:
                z = z**2 + c
                n += 1
            return n

        # Parameters 
        width, height = 800, 800
        xmin, xmax = -2.5, 1.5
        ymin, ymax = -2, 2
        maxiter = 100

        mandelbrot_set = np.zeros((width, height))

        for x in range(width):
            for y in range(height):
                real = xmin + (x / width) * (xmax - xmin)
                imag = ymin + (y / height) * (ymax - ymin)
                c = complex(real, imag)

                mandelbrot_set[x, y] = mandelbrot(c, maxiter)

        plt.figure(figsize=(10, 10))
        plt.imshow(
            mandelbrot_set.T,
            cmap="inferno",
            extent=[xmin, xmax, ymin, ymax]
        )
        plt.colorbar()
        plt.title("Fractal do Conjunto de Mandelbrot")

        plt.savefig(os.path.join(results_dir, f"mandelbrot_z0={re}_{im}.png"))
        plt.close()
