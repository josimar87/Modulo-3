#Q2
# Ler as idades de Juliana e Cris
idade_juliana = int(input("Digite a idade de Juliana: "))
idade_cris = int(input("Digite a idade de Cris: "))

# Verificar se pelo menos uma é maior de 17 anos
pode_entrar = idade_juliana > 17 or idade_cris > 17

# Imprimir o resultado
print(pode_entrar)
