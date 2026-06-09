# Mineração de Dados: Classificação com Árvore de Decisão

Este é um exemplo prático e didático de Aprendizado de Máquina Supervisionado utilizando a biblioteca Scikit-Learn em Python. O objetivo principal é demonstrar o funcionamento básico de um algoritmo de classificação.

## 🎯 O que este código faz?
* **Criação de Dados Didáticos:** Define um conjunto de dados de treino simples ($X$ com coordenadas numéricas e $Y$ com as classes 'T' ou 'F').
* **Modelo de Árvore de Decisão:** Instancia um classificador `DecisionTreeClassifier` utilizando a **Entropia (Ganho de Informação)** como critério de divisão dos nós.
* **Treinamento e Predição:** Treina o modelo com os dados disponíveis e realiza predições para novos pontos de teste invisíveis.
* **Visualização Gráfica:** Gera e exibe o gráfico da estrutura da árvore de decisão gerada através da biblioteca Matplotlib.

## 🛠️ Tecnologias e Bibliotecas Utilizadas
* **Python**
* **Scikit-Learn** (Módulo `tree` para criação do modelo)
* **Matplotlib** (Módulo `pyplot` para plotagem do gráfico da árvore)

## 🚀 Como Executar o Projeto
1. Certifique-se de ter o Python instalado em sua máquina.
2. Instale as dependências necessárias executando:
   ```bash
   pip install scikit-learn matplotlib
   ```
3. Execute o arquivo principal:
   ```bash
   python aprendendo_com_arvore_decisao.py
   ```
