import time



palavras = list()


caminho_arquivo = "/home/wendell/Documentos/trabalho estacio/projeto/texto.txt"



with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:

    for linha in arquivo:

        # Separando a linha em palavras
        itens = linha.split()

        # Adicionando cada palavra na lista
        for palavra in itens:
            palavras.append(palavra)



bubble_lista = palavras.copy()

inicio = time.time()

for i in range(len(bubble_lista)):

    for j in range(0, len(bubble_lista) - i - 1):

        if bubble_lista[j] > bubble_lista[j + 1]:

            bubble_lista[j], bubble_lista[j + 1] = (
                bubble_lista[j + 1],
                bubble_lista[j]
            )

fim = time.time()

print("\n===== BUBBLE SORT =====")
print(bubble_lista)
print(f"Tempo de execução: {fim - inicio:.6f} segundos")



selection_lista = palavras.copy()

inicio = time.time()

for i in range(len(selection_lista)):

    menor = i

    for j in range(i + 1, len(selection_lista)):

        if selection_lista[j] < selection_lista[menor]:

            menor = j

    selection_lista[i], selection_lista[menor] = (
        selection_lista[menor],
        selection_lista[i]
    )

fim = time.time()

print("\n===== SELECTION SORT =====")
print(selection_lista)
print(f"Tempo de execução: {fim - inicio:.6f} segundos")



sort_lista = palavras.copy()

inicio = time.time()

sort_lista.sort()

fim = time.time()

print("\n===== SORT() NATIVO =====")
print(sort_lista)
print(f"Tempo de execução: {fim - inicio:.6f} segundos")



saida = "/home/wendell/Documentos/trabalho estacio/projeto/palavras_ordenadas.txt"

with open(saida, "w", encoding="utf-8") as novo_arquivo:

    for palavra in sort_lista:

        novo_arquivo.write(palavra + "\n")

print("\nArquivo 'palavras_ordenadas.txt' criado com sucesso!")