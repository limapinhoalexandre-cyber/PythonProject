
# ==========================================================
# ATIVIDADE 6 - GRAFICOS COM MATPLOTLIB
# BASE DE DADOS: alunos_senai_sig.csv
# ==========================================================

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ==========================================================
# 1. CARREGANDO A BASE DE DADOS
# ==========================================================

# Identifica a pasta onde este arquivo Python está salvo
pasta_projeto = Path(__file__).parent

# Localiza o arquivo CSV na mesma pasta do programa
arquivo_csv = pasta_projeto / "alunos_senai_sig.csv"

# Carrega os dados
df = pd.read_csv(arquivo_csv)

# Cria uma pasta para salvar os graficos
pasta_graficos = pasta_projeto / "graficos"
pasta_graficos.mkdir(exist_ok=True)

print("BASE DE DADOS CARREGADA COM SUCESSO!")
print("Total de alunos:", len(df))

print("\nQuantidade de alunos por curso:")
print(df["Curso"].value_counts())


# ==========================================================
# GRAFICO 1 - MAIORES E MENORES MEDIAS DE CADA CURSO
# ==========================================================

# Calcula a maior e a menor media de cada curso
medias_cursos = df.groupby("Curso")["Media_Final"].agg(
    Maior_Media="max",
    Menor_Media="min"
)

print("\nMAIORES E MENORES MEDIAS POR CURSO:")
print(medias_cursos)

# Montando o grafico
ax = medias_cursos.plot(
    kind="bar",
    figsize=(10, 6),
    color=["royalblue", "tomato"],
    width=0.7
)

plt.title("Maiores e Menores Medias por Curso", fontsize=14)
plt.xlabel("Cursos")
plt.ylabel("Media dos Alunos")
plt.xticks(rotation=0)
plt.ylim(0, 11)
plt.legend(["Maior Media", "Menor Media"])
plt.grid(axis="y", linestyle="--", alpha=0.4)

# Exibindo os valores nas barras
for container in ax.containers:
    ax.bar_label(container, fmt="%.1f", padding=3)

plt.tight_layout()

# Salvando a imagem
plt.savefig(
    pasta_graficos / "grafico1_maiores_menores_medias.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ==========================================================
# GRAFICO 2 - NOTAS DE DESIGN E JAVA (PLOT)
# ==========================================================

# Filtrando os alunos de Design e Java
design = df[df["Curso"] == "Design"].reset_index(drop=True)
java = df[df["Curso"] == "Java"].reset_index(drop=True)

# Criando os eixos com a quantidade de alunos de cada curso
x_design = range(1, len(design) + 1)
x_java = range(1, len(java) + 1)

plt.figure(figsize=(12, 6))

# Linha com as notas de Design
plt.plot(
    x_design,
    design["Media_Final"],
    marker="o",
    linestyle="-",
    linewidth=2,
    label="Design"
)

# Linha com as notas de Java
plt.plot(
    x_java,
    java["Media_Final"],
    marker="o",
    linestyle="-",
    linewidth=2,
    label="Java"
)

# Identificando a maior nota de Design
indice_design = design["Media_Final"].idxmax()
maior_design = design.loc[indice_design]

# Identificando a maior nota de Java
indice_java = java["Media_Final"].idxmax()
maior_java = java.loc[indice_java]

# Marcando a maior nota de Design
plt.scatter(
    indice_design + 1,
    maior_design["Media_Final"],
    color="red",
    marker="*",
    s=250,
    zorder=5
)

plt.annotate(
    f"Maior nota\n{maior_design['Nome']}: {maior_design['Media_Final']}",
    xy=(indice_design + 1, maior_design["Media_Final"]),
    xytext=(10, -35),
    textcoords="offset points",
    arrowprops=dict(arrowstyle="->")
)

# Marcando a maior nota de Java
plt.scatter(
    indice_java + 1,
    maior_java["Media_Final"],
    color="red",
    marker="*",
    s=250,
    zorder=5
)

plt.annotate(
    f"Maior nota\n{maior_java['Nome']}: {maior_java['Media_Final']}",
    xy=(indice_java + 1, maior_java["Media_Final"]),
    xytext=(-100, -45),
    textcoords="offset points",
    arrowprops=dict(arrowstyle="->")
)

plt.title("Comparativo das Notas - Design x Java", fontsize=14)
plt.xlabel("Alunos")
plt.ylabel("Media Final")
plt.xticks(range(1, 16))
plt.ylim(0, 11)
plt.legend()
plt.grid(True, linestyle="--", alpha=0.4)

plt.tight_layout()

# Salvando a imagem
plt.savefig(
    pasta_graficos / "grafico2_notas_design_java.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ==========================================================
# GRAFICO 3 - APROVACAO E REPROVACAO NO CURSO DE PYTHON
# ==========================================================

# Filtrando somente os alunos de Python
python = df[df["Curso"] == "Python"]

# Verificando aprovacao e reprovacao
# Media igual ou superior a 7 = aprovado
aprovados = (python["Media_Final"] >= 7).sum()
reprovados = (python["Media_Final"] < 7).sum()

print("\nRESULTADO DO CURSO DE PYTHON:")
print("Aprovados:", aprovados)
print("Reprovados:", reprovados)

# Dados para o grafico
quantidades = [aprovados, reprovados]
categorias = ["Aprovados", "Reprovados"]

# Criando o grafico de pizza
plt.figure(figsize=(8, 8))

plt.pie(
    quantidades,
    labels=categorias,
    autopct="%1.1f%%",
    startangle=90,
    explode=(0.05, 0),
    shadow=True
)

plt.title("Aprovacao e Reprovacao - Curso de Python", fontsize=14)

plt.tight_layout()

# Salvando a imagem
plt.savefig(
    pasta_graficos / "grafico3_aprovacao_python.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ==========================================================
# FINALIZACAO
# ==========================================================

print("\n======================================")
print("TODOS OS GRAFICOS FORAM GERADOS!")
print("As imagens estao salvas na pasta:", pasta_graficos)
print("======================================")
