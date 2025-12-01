# Conjuntos de Mandelbrot: Geração e Visualização de Fractais

Este repositório contém scripts em Python para gerar e visualizar fractais dos conjuntos de Mandelbrot e Julia, como parte do projeto da disciplina **EE400 - Métodos da Engenharia Elétrica**.

## Scripts

### 1. `mandelbrot.py`

Gera imagens do [**Conjunto de Mandelbrot**](https://pt.wikipedia.org/wiki/Conjunto_de_Mandelbrot), conjunto de números complexos `c` para os quais a sequência definida por:

\[ z_{n+1} = z_n^2 + c \]

com \( z_0 = 0 \), permanece limitada. O script explora como diferentes valores iniciais de `z0` afetam a forma do fractal gerado.

-   **Funcionamento**: Itera sobre diferentes valores de `z0` e salva as imagens resultantes na pasta `mandelbrot_results`.

### 2. `julia.py`

Gera imagens do [**Conjunto de Julia**](https://pt.wikipedia.org/wiki/Conjunto_de_Julia). Para um número complexo fixo `c`, o conjunto de Julia é o conjunto de todos os pontos `z0` no plano complexo para os quais a sequência:

\[ z_{n+1} = z_n^2 + c \]

permanece limitada. O script gera fractais para diferentes valores de `c`.

-   **Funcionamento**: Itera sobre uma lista de constantes `c` e salva as imagens dos fractais de Julia correspondentes na pasta `julia_results`.

### 3. `multibrot.py`

Gera uma visualização comparativa do Conjunto de Mandelbrot usando diferentes **raios de escape**. O raio de escape é o valor `R` tal que, se `|z_n| > R`, a sequência é considerada divergente.

-   **Funcionamento**: Gera um multiplot que compara os conjuntos de Mandelbrot para diferentes raios de escape e salva a imagem resultante na pasta `multibrot_results`.

## Dependências

Os scripts utilizam as seguintes bibliotecas Python:

-   `numpy`: Para cálculos numéricos.
-   `matplotlib`: Para a geração das imagens.

Você pode instalar as dependências com:

```bash
pip install numpy matplotlib
```

## Como Usar

1.  **Clone o repositório**:
    ```bash
    git clone <url-do-repositorio>
    cd Conjunto-de-Mandelbrot
    ```
2.  **Instale as dependências**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Execute os scripts individualmente**:
    ```bash
    python mandelbrot.py
    python julia.py
    python multibrot.py
    ```
4.  **Verifique os resultados**: As imagens geradas estarão nas pastas `mandelbrot_results`, `julia_results`, e `multibrot_results`, respectivamente.
