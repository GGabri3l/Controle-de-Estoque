import threading
import time
from queue import Queue

fila = Queue()
itensNoEstoque = 5
itensNovos = int(input("Digite a quantidade de itens novos adicionados no estoque:")) + 1
itensRetirados = int(input("Digite a quantidade de itens retirados do estoque:")) + 1
totalItens = itensNoEstoque + ((itensNovos - 1) - (itensRetirados-1))

def estoquista():
    for i in range(itensNovos):
        print("Foram adicionados:", i, "itens no estoque")
        fila.put(i)
        time.sleep(1)
        if i >= itensNovos - 1:
            for j in range(itensRetirados):
                print("Foram retirados", j, "itens do estoque")
                fila.put(j)
                time.sleep(1)

def sistema():
    for i in range(itensNovos):
        itens = fila.get()
        print(itens, "itens foram adicionados no sistema")
        time.sleep(1)
        if i >= itensNovos - 1:
            for j in range(itensRetirados):
                itensRemovidos  = fila.get()
                print(itensRemovidos, "itens foram retidados do sistema")
                time.sleep(1)

t1 = threading.Thread(target=estoquista)
t2 = threading.Thread(target=sistema)

t1.start()
t2.start()

t1.join()
t2.join()

mensagemSucesso = "Todos os itens novos/removidos do estoque foram atualizados no sistema"
mensagemErro = "Erro, quantidade negativa de itens no estoque"
messagemZerado = "Sem itens no estoque"
mensagemFinal = f"O total de itens no estoque é: {totalItens}"

if totalItens == 0:
    print(mensagemSucesso)
    print(messagemZerado)

elif totalItens <= -1:
    print(mensagemErro)
    
else:
    print(mensagemSucesso)
    print(mensagemFinal)