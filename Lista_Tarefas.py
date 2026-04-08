import os

lista = []
while True:
    print("Selecione uma opção:")
    opcao = input("[A]dicionar, [L]istar, [R]emover: ")

    if opcao == "A":
        os.system("cls")
        tarefa = input("Tarefa:")
        lista.append(tarefa)

    elif opcao == "R":
        print("R")
        indice_str = input("Selecione a tarefa que deseja apagar: ")

        try:
            indice = int(indice_str)
            del lista[indice]
        except ValueError:
            print("Não foi possível apagar este índice")
        except IndexError:
            print("Indice não existe na lista")
        except Exception:
            print("Erro desconhecido")

    elif opcao == "L":
        os.system("cls")

        if len(lista) == 0:
            print("Nada para listar")

        for i, tarefa in enumerate(lista):
            print(i, tarefa)
    else:
        print("Você não inseriu uma opção")
