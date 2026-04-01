from menus import validacao_respostaUser, informacoes_menus, exibir_mensagem, voltar_menu

usuarios_registrados = list()

class Usuario:
    nome = ""
    setor = ""
    problema = ""

def menu_agendamento():
    print("HelpBot: Faça seu agendamento para atendimento técnico.")

    validacao = voltar_menu(True)
    if validacao == False:
        return "voltar"

    print()
    
    global usuarios_registrados
    
    print(">> Digite seu nome e setor para atendimento.")

    usuario = Usuario()
    usuario.nome = input("Nome = ")
    usuario.setor = input("Setor = ")
    print()

    detalhes = list(informacoes_menus("agendamento"))
    respostaUser = validacao_respostaUser(len(detalhes))

    for indice, valor in enumerate(detalhes):
        if respostaUser == indice+1:
            usuario.problema = valor

    usuarios_registrados.append(usuario)

    exibir_mensagem("Agendamento realizado com sucesso!", 
                    f"Nome: {usuario.nome} - Setor: {usuario.setor} - Problema: {usuario.problema}" )
    
    validacao = voltar_menu(False)
    if validacao == False:
        return "voltar"
               

def menu_cancelar_agendamento():
    if(len(usuarios_registrados) == 0):
        exibir_mensagem("HelpBot: Não há agendamentos registrados.", "") 
       
    else:
        print("HelpBot: Agendamentos registrados abaixo:")
        for indice, usuario in enumerate(usuarios_registrados):
            print(f"- Agendamento nº {indice+1}: {usuario.nome}, {usuario.setor}, {usuario.problema}")

        print()

        validacao = voltar_menu(True)
        if validacao == False:
            return "voltar"

        print()
        print("Qual agendamento deseja cancelar?\n")
        numero_usuario = int(input("Usuário: "))
        
        usuario = usuarios_registrados[numero_usuario-1]
        usuarios_registrados.remove(usuario)

        exibir_mensagem(f"Agendamento nº {numero_usuario} cancelado.", f"{usuario.nome}, {usuario.setor}, {usuario.problema}")
        print()  
        
    validacao = voltar_menu(False)
    if validacao == False:
        return "voltar"               