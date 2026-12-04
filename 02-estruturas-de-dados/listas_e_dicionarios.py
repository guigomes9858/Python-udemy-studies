"""02 - Estruturas de dados: listas e dicionários."""

# Lista de linguagens que estou estudando
linguagens = ["Python", "JavaScript", "HTML", "CSS"]
linguagens.append("SQL")
print("Linguagens:", ", ".join(linguagens))
print("Primeira:", linguagens[0])
print("Total:", len(linguagens))

# Dicionário com dados de uma aluna (exemplo fictício)
aluno = {"nome": "Ana", "curso": "Análise e Desenvolvimento de Sistemas"}
print(f"{aluno['nome']} cursa {aluno['curso']}")

# Lista de dicionários
alunos = [
    {"nome": "Ana", "nota": 9.0},
    {"nome": "Bruno", "nota": 7.5},
]
media = sum(a["nota"] for a in alunos) / len(alunos)
print(f"Média da turma: {media:.1f}")
