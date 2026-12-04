"""01 - Fundamentos: variáveis, tipos e entrada de dados."""

# Exemplo com dados fictícios, só para estudar os tipos
nome = "Ana"
idade = 25
altura = 1.78
estudante = True

print(f"Nome: {nome} ({type(nome).__name__})")
print(f"Idade: {idade} ({type(idade).__name__})")
print(f"Altura: {altura} ({type(altura).__name__})")
print(f"Estudante: {estudante} ({type(estudante).__name__})")

# Conversão de tipos
numero_texto = "42"
numero = int(numero_texto)
print(f"{numero_texto!r} convertido para int: {numero} ({type(numero).__name__})")
