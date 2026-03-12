limite_mochila = 23
peso_itens = 0
itens = []

nome = input("Digite seu nome: ")

while True:
    item = input("Digite o nome do item (ou 'sair' para encerrar): ")

    if item.lower() == 'sair':
        break

    peso = float(input("Digite o peso do item: "))

    if peso_itens + peso <= limite_mochila:
        itens.append((item, peso))
        peso_itens += peso
        print(f"Item '{item}' adicionado.")
    else:
        print(f"Não é possível adicionar '{item}'. Peso excede a capacidade da mochila.")

print(f"\n Na mochila de {nome} tem:")

print("\nItens na mochila:")
for item, peso in itens:
    print(f"- {item}: {peso} kg")

print(f"\nPeso total dos itens: {peso_itens} kg")
print(f"Espaço restante: {limite_mochila - peso_itens} kg")