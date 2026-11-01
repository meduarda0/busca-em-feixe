# Busca em Feixe

Projeto desenvolvido para implementar o algoritmo de Busca em Feixe (Beam Search) aplicado a um problema de busca de rotas entre cidades. A implementação utiliza uma matriz de distâncias entre cinco cidades e busca construir uma rota que visite todas elas, retornando à cidade inicial ao final do percurso.

## Funcionamento

O algoritmo inicia a busca a partir de uma cidade definida e expande os caminhos possíveis a cada nível.

Após gerar os novos caminhos, eles são ordenados de acordo com o custo acumulado. Apenas os melhores caminhos são mantidos para a próxima etapa da busca, de acordo com o valor definido para o tamanho do feixe (`beam_width`).

No projeto, a busca é executada com:

- Cidade inicial: A
- Número de cidades: 5
- Tamanho do feixe: 2

Ao final, o algoritmo seleciona a melhor rota encontrada entre os caminhos mantidos e calcula o custo total, incluindo o retorno à cidade inicial.

## Tecnologias utilizadas

- Python

## Estrutura do algoritmo

A implementação utiliza:

- Uma matriz para representar as distâncias entre as cidades.
- Expansão dos caminhos possíveis sem repetir cidades já visitadas.
- Ordenação dos caminhos pelo menor custo acumulado.
- Seleção dos melhores caminhos de acordo com o tamanho do feixe.
- Retorno à cidade inicial para completar a rota.

## Como executar

Clone o repositório:

```bash
git clone https://github.com/meduarda0/busca-em-feixe.git
```

Acesse a pasta do projeto:

```bash
cd busca-em-feixe
```

Execute o arquivo Python:

```bash
python nome-do-arquivo.py
```

Substitua `nome-do-arquivo.py` pelo nome do arquivo principal do projeto.

## Objetivo

O projeto foi desenvolvido com finalidade acadêmica para estudar a aplicação de algoritmos de busca heurística e compreender como o tamanho do feixe influencia a seleção dos caminhos explorados.
