lista = []

opcao = 8 
while opcao != 5:
    opcao = int(input(" 1- Add item \n 2- renomear um item na lista \n 3- remove um item da lista \n 4- limpa a lista toda \n 5- sai do sistema \n"))
if opcao == 1:
    item = input("Que item deseja colocar? ")
    lista.append(item)
elif opcao == 2:
    item_antigo = input("Que item deseja renomear? \n")
if item_antigo in lista:
    item_novo = input("Digite o novo nome do item: \n ")
    indice = lista.index(item_antigo)
    lista[indice] = item_novo
    print(f"Item '{item_antigo}' renomeado para '{item_novo}'.")
elif opcao == 3:
    item = input("Que item deseja remover da lista? ")
    lista.remove
elif opcao == 4:
    lista.clean()
    print("lista apagada com sucesso! ")
else:
    print("Voce saiu do sistema!!")