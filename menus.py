import os
from dados import menus

def limpar_console():
    os.system('cls' if os.name == 'nt' else 'clear')         


def menu_principal():
    opcoes = informacoes_menus("principal")
    respostaUser = validacao_respostaUser(len(opcoes))

    match respostaUser:
        case 1: return "problemas"
        case 2: return "agendamento"
        case 3: return "cancelar agendamento"
        case 4: return "sair"   


def menu_problemas(): 
    opcoes = informacoes_menus("problemas")
    respostaUser = validacao_respostaUser(len(opcoes))

    match respostaUser:
        case 1:
            limpar_console()
            return submenu_problemas(0, opcoes)
        case 2:
            limpar_console()
            return submenu_problemas(1, opcoes)
        case 3:
            limpar_console()
            return submenu_problemas(2, opcoes)
        case 4:
            limpar_console()
            return submenu_problemas(3, opcoes)
        case 5:
            limpar_console()
            return "voltar"


def submenu_problemas(indice, problemas_opcoes):
    contador = 0
    chaves = list(problemas_opcoes.keys())

    topico = chaves[indice]
    opcoes = problemas_opcoes[topico]

    print("HelpBot: Detalhe sobre o problema.")
    for valores in opcoes["problema"]:
        contador += 1
        print(f"{contador} - {valores}")

    print() 
    respostaUser = validacao_respostaUser(len(chaves))

    if respostaUser == 5:
        return "voltar"

    exibir_mensagem("Solução para o problema.", opcoes["solucao"][respostaUser-1])
    validacao = voltar_menu(False)
    if validacao == False:
        return "voltar" 
    

def voltar_menu(continuacao):
    if continuacao:
        print(">> Para continuar, digite 1.")
        print(">> Para voltar ao menu principal, digite 2.")
        print()
        respostaUser = validacao_respostaUser(2, 1)
        return respostaUser == 1 

    print(">> Para voltar ao menu principal, digite 2.")
    print()
    respostaUser = validacao_respostaUser(2, 2)
    return False


def exibir_mensagem(mensagem, detalhe):
    limpar_console()
    print("-"*100)
    print(f"HelpBot: {mensagem}")
    print(f"*** {detalhe}")
    print("-"*100)
    print()


def informacoes_menus(menu):
    contador = 0
    informacoes = {}
    detalhes = {}

    for atributo, valor in menus.items():
        if(menu == atributo):
            informacoes = valor

    for atributo, valor in informacoes.items():
        if(atributo == "titulo"):
            print(valor)

        if(atributo == "opcoes"):
            detalhes = valor
            for opcao in detalhes:
                contador += 1
                print(f"{contador} - {opcao}")                 
    print()
    return detalhes    


def validacao_respostaUser(maximo, minimo=1):
    print()
    while True:
        try:           
            print("\033[A\033[2K" * 1, end="")
            print("Usuário: ", end="") 
            respostaUser = int(input())

            if respostaUser <= maximo and respostaUser >= minimo:
                return respostaUser
      
        except:
            pass
