#Módulo 3 - Condicionais

# Ler a distância e o peso
distancia = float(input("Digite a distância da entrega em km: "))
peso = float(input("Digite o peso do pacote em kg: "))

# Calcular o valor do frete por kg
if distancia <= 100:
    valor_kg = 1
elif distancia <= 300:
    valor_kg = 1.5
else:
    valor_kg = 2

# Calcular o valor do frete
valor_frete = peso * valor_kg

# Acrescentar taxa para pacotes pesados
if peso > 10:
    valor_frete += 10

# Imprimir o valor do frete
print(f"Valor do frete: R${valor_frete:.2f}")

