# 🗳️ PyVotação — Análise e Apuração de Dados Eleitorais

Script em Python desenvolvido para automatizar a apuração de votos de uma eleição estadual a partir de uma base de dados em CSV, substituindo a contagem manual por um relatório estatístico rápido e preciso.
 

---

## 🎯 Sobre o Projeto

O objetivo deste projeto é processar um conjunto de dados eleitorais (`dados_eleicao.csv`) contendo registros com **ID do eleitor**, **Município** e **Candidato**, consolidando os resultados e exportando um relatório final formatado em texto.
Além disso, colocar em prática conhecimentos básicos e demonstrar progressão no conhecimento da linguagem, visto que é um projeto guiado (não original).

### Funcionalidades
- **Leitura e tratamento de dados:** Leitura linha a linha do arquivo CSV ignorando o cabeçalho.
- **Contabilização dinâmica:** Agrupamento e contagem de votos por candidato utilizando dicionários (`dict`).
- **Cálculo de métricas:** Apuração do total geral de votos e do percentual obtido por cada participante.
- **Ordenação e vencedor:** Classificação automática do ranking em ordem decrescente e identificação do candidato vencedor.
- **Exportação automática:** Geração do arquivo `resultado.txt` com o resumo completo da eleição.

---

## 📂 Estrutura do Projeto

```text
pyvotacao/
├── .gitignore         # Arquivos e pastas ignorados pelo Git
├── README.md          # Documentação do projeto
├── dados_eleicao.csv  # Base de dados de entrada com os registros de votos
├── pyvotacao.py       # Script principal com a lógica de apuração
└── resultado.txt      # Relatório final gerado pelo script
```

---

## 🛠️ Tecnologias Utilizadas

- **Python 3** (Manipulação de arquivos `open()`, dicionários, f-strings, funções `lambda` para ordenação e lógica pura, sem modularizar.)

---

## 🚀 Como Executar

1. **Clone este repositório:**
   ```bash
   git clone https://github.com/damastorjose/pyvotacao.git

   ```

2. **Acesse a pasta do projeto:**
   ```bash
   cd pyvotacao
   ```

3. **Execute o script:**
   ```bash
   python pyvotacao.py
   ```
   *(Após a execução, o arquivo `resultado.txt` será criado ou atualizado na mesma pasta).*

---

## 📊 Exemplo de Saída (`resultado.txt`)

```text
Resultados Eleitorais
-------------------------
Total de votos: 3521001
-------------------------
Khan: 63.0% (2218231)
Correy: 20.0% (704200)
Li: 14.0% (492940)
O'Tooley: 3.0% (105630)
-------------------------
Vencedor: Khan
-------------------------
```
