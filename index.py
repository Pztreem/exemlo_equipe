def limpa_tela ():
    import os
    os.system('cls')

def main ():
    print("sistema inicializado com sucesso...")

    produto = {
        "codigo": 730,
        "nome": "garafa",
        "preco": 50,
        "quantidade": 500,
        "categoria": "objeto"

     }

    print(produto["nome"])
    print(produto["codigo"])
    print(produto["quantidade"])
    print(produto["categoria"])

limpa_tela()
main()