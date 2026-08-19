# Lista de Exercícios - Fundamentos de Python

Repositório destinado à entrega dos 15 exercícios práticos de programação em Python. Os códigos abordam conceitos fundamentais da graduação em Tecnologia da Informação, como estruturas de decisão, laços de repetição, funções e resolução de problemas matemáticos.

## 📋 Descrição dos Arquivos

Abaixo está o detalhamento completo dos 15 códigos enviados neste pacote. Cada script conta com anotações internas (Microdefesa) que explicam o raciocínio lógico por trás das escolhas de sintaxe e estrutura.

* **`exercicio1.py` (Classificador Acadêmico):** Calcula a média de três notas e utiliza condicionais encadeadas (`if/elif/else`) ordenadas estrategicamente para filtrar o status (de Reprovado a Aprovado com destaque) sem sobreposição de regras.
* **`exercicio2.py` (Ano Bissexto):** Aplica a regra matemática do calendário gregoriano para validação de anos bissextos, isolando a exceção dos anos seculares divisíveis por 100.
* **`exercicio3.py` (Maior e Menor Valor):** Analisa três entradas inteiras avaliando a variação de grandeza entre elas. A lógica acumula comparações em variáveis separadas para lidar corretamente com casos de empate.
* **`exercicio4.py` (Operadores Lógicos):** Avalia a convergência de duas regras simultâneas (estar no intervalo de 10 a 50 `and` ser par), demonstrando o comportamento do operador restritivo lógico.
* **`exercicio5.py` (Contagem Regressiva e Divisibilidade):** Executa um decremento constante a partir de um valor de entrada até 0, identificando no processo quais números da sequência são perfeitamente divisíveis por 5.
* **`exercicio6.py` (Soma de Múltiplos):** Percorre um intervalo iterativo até um limite definido, filtrando e acumulando a soma apenas dos valores que são múltiplos do divisor escolhido.
* **`exercicio7.py` (Fatorial):** Calcula o fatorial de um número iterativamente, aplicando corretamente o elemento neutro da multiplicação (1) no ponto de partida do acumulador.
* **`exercicio8.py` (Gerador de Sequência):** Implementa uma progressão numérica utilizando iteração controlada. O loop é estruturado com base na *quantidade* de elementos gerados, e não no valor limite numérico.
* **`exercicio9.py` (Soma dos Dígitos):** Isola e soma cada dígito de um número usando sucessivas operações de módulo (`% 10`) e divisão inteira (`// 10`).
* **`exercicio10.py` (Cálculo de Potência):** Calcula a potência de forma iterativa, tratando corretamente o caso de expoente zero e aplicando o elemento neutro da multiplicação no início do acumulador.
* **`exercicio11.py` (Calculadora Modular):** Separa a lógica de execução matemática das chamadas de interface no terminal. Usa o `return` para devolver resultados e trata exceções matemáticas, como a impossibilidade de divisão por zero.
* **`exercicio12.py` (Inversor de Números):** Inverte a ordem dos dígitos de um número inteiro, demonstrando que, para o tipo `int` no Python, zeros à esquerda perdem valor posicional e são ignorados automaticamente.
* **`exercicio13.py` (Classificador Numérico):** Analisa o número classificando-o como positivo/negativo e par/ímpar, aplicando um tratamento inicial isolado para a neutralidade do zero, evitando que ele caia em validações erradas.
* **`exercicio14.py` (Verificador de Primos):** Conta a quantidade de divisores exatos de um número dentro de um laço, confirmando se o total é exatamente 2 (divisível apenas por 1 e por ele mesmo).
* **`exercicio15.py` (Validador de Palíndromo):** Verifica se um número é palíndromo através de inversão algébrica, preservando obrigatoriamente o valor original em uma variável separada para a comparação lógica final.

## 🚀 Como Executar

Certifique-se de ter o interpretador Python 3.x instalado em seu ambiente. 
Para testar qualquer um dos exercícios, abra o terminal, navegue até a pasta local do repositório e execute:

```bash
python nome_do_arquivo.py
```
