# Projeto 1 de CPD - Avaliação de Desempenho (Memória e Multi-core)

Este repositório contém o código-fonte, scripts de automação e resultados da avaliação de desempenho da multiplicação de matrizes. O objetivo principal deste projeto é estudar o impacto da hierarquia de memória (cache) e da paralelização (multi-core) no desempenho do processador.

## ⚙️ Como Executar o Projeto

### Pré-requisitos
* Compilador C++ (`g++`) com suporte OpenMP.
* Java Development Kit (JDK).
* Ferramenta Linux `perf` instalada e configurada.
* Python 3 com a biblioteca `matplotlib` para geração de gráficos.

Para instalar as dependências de Python necessárias:
```bash
python3 -m pip install matplotlib

sudo python3 collect.py

para correr individualmente

# C++
g++ -O2 -fopenmp matrixproduct.cpp -o matrixproduct
./matrixproduct <modo> <tamanho> <threads/bloco> <diretiva_omp>

# Java
javac matrixproduct.java
java -cp . MatrixMult <modo> <tamanho>


Os Gráficos Obrigatórios (A Pedido do Professor)

Gráficos 1 e 3 (GFlops da Parte 1): * O que o PDF pede: "Represent in one or more graphs the performance achieved in GFlop/s for all experiments." 

O que foi gerado: O Gráfico 1 compara o GFlop/s das versões Standard vs Line (C++ e Java) para matrizes de 1024 a 3072. O Gráfico 3 mostra o GFlop/s da versão por Blocos (128, 256, 512) para matrizes de 4096 a 10240. Isto cobre todas as tuas experiências da Parte 1.

Gráficos 4 e 5 (GFlops e Speedup da Parte 2):

O que o PDF pede: "Execute the program for 4, 8, 12, 16, 20, 24 threads for matrixes of size 8192x8192. Plot the graph of GFlop/s (...) and Speedup." 

O que foi gerado: O Gráfico 4 traça a curva de GFlops em função do número de threads, e o Gráfico 5 traça o Speedup alcançado também em função das threads, comparando as três diretivas exigidas (parallel for, for simd, e collapse(2)).

O Gráfico Extra (Para a Nota Máxima)

Gráfico 2 (L1 Cache Misses da Parte 1): * O que o PDF pede: O guião diz "Measures relevant processor counters with perf. Compare and draw conclusions." 

O que foi gerado: Embora o professor não peça especificamente "façam um gráfico da cache", ele pede para comparar os contadores e tirar conclusões. Colocar os milhares de milhões de falhas de cache num gráfico de linhas visual (Gráfico 2) torna a tua justificação sobre a "Localidade Espacial" irrefutável durante a tua apresentação.
