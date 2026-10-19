# 1. Cria o vetor de dados
valores = [12, 45, 7, 89, 23]

# 2. Percurso baseado em índice, identificando menor e maior
menor = valores[0]
maior = valores[0]
pos_menor = 0
pos_maior = 0

for i in range(len(valores)):
    if valores[i] < menor:
        menor = valores[i]
        pos_menor = i
    if valores[i] > maior:
        maior = valores[i]
        pos_maior = i

# 3 e 4. Relatório posicional detalhado
print("=== RELATÓRIO POSICIONAL ===")
for i in range(len(valores)):
    print(f"Posição {i}: valor = {valores[i]}")

print()
print(f"Menor valor: {menor} (posição {pos_menor})")
print(f"Maior valor: {maior} (posição {pos_maior})")
