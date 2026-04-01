from menus import menu_principal, menu_problemas, limpar_console
from agendamento import menu_agendamento, menu_cancelar_agendamento

def main():
    menusNavegacao = {
        "principal": menu_principal,
        "problemas": menu_problemas,
        "agendamento": menu_agendamento,
        "cancelar agendamento": menu_cancelar_agendamento
    }

    historicoNavegacao = list()
    menuAtual = "principal"
    historicoNavegacao.append(menuAtual)

    while True: 
        limpar_console()
        menuAtual = menusNavegacao[menuAtual]() 

        if menuAtual == "sair":
            break
        elif menuAtual == "voltar":
            limpar_console()
            historicoNavegacao.pop()
            menuAtual = historicoNavegacao[-1]
        else:
            historicoNavegacao.append(menuAtual)
    

if __name__ == "__main__":
    main()

