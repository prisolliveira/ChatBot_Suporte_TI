menus = {
    "principal": {
        "titulo": "HelpBot: Olá! Suporte TI, em que posso ajudar?",
        "opcoes": ["Problemas comuns", "Agendar atendimento técnico", "Cancelar agendamento", "Sair"]
    },
    "problemas": {
        "titulo": "HelpBot: Qual tópico do problema?",
        "opcoes": {
            "Site da Prefeitura": {
                "problema": [
                    "Não consigo acessar o site",
                    "Não consigo emitir documento",
                    "Não consigo fazer login no portal",
                    "Página apresenta erro ou não carrega",
                    "Voltar"
                ],
                "solucao": [
                    "Limpe o cache do navegador com Ctrl+Shift+Delete e tente novamente.",
                    "Verifique se seu CPF/CNPJ está correto no cadastro. Se persistir, agende atendimento.",
                    "Confirme seu usuário com o RH. Se a senha estiver correta, entre em contato com o TI.",
                    "Tente acessar por outro navegador (Chrome, Firefox, Edge).",
                    ""
                ]
            },
            "Senhas e E-mails": {
                "problema": [
                    "Esqueci minha senha",
                    "Não consigo acessar o e-mail",
                    "Não estou recebendo e-mails",
                    "Minha conta foi bloqueada",
                    "Voltar"
                ],
                "solucao": [
                    "Compareça pessoalmente ao setor de TI com seu crachá para redefinição de senha.",
                    "Verifique se o Caps Lock está ativado. Se não conseguir acessar, procure o TI.",
                    "Verifique sua caixa de spam. Se o problema persistir, agende um atendimento.",
                    "Aguarde 15 minutos e tente novamente. Se continuar bloqueada, agende atendimento técnico."
                ]
            },
            "Impressora": {
                "problema": [
                    "Impressora não imprime",
                    "Papel preso",
                    "Não aparece no computador",
                    "Impressão está borrada ou com falhas",
                    "Voltar"
                ],
                "solucao": [
                    "Verifique se está ligada e conectada. Cancele os trabalhos na fila de impressão.",
                    "Desligue a impressora, remova o papel com cuidado e recoloque alinhado.",
                    "Verifique o cabo USB. Tente reiniciar o computador e a impressora.",
                    "Verifique o nível de tinta ou toner. Se estiver adequado, agende manutenção com o TI.",
                    ""
                ]
            },
            "Computador": {
                "problema": [
                    "Computador não liga",
                    "Computador lento/travando",
                    "Tela azul",
                    "Computador desliga sozinho",
                    "Voltar"
                ],
                "solucao": [
                    "Verifique o cabo de energia e a tomada. Se não ligar, agende atendimento técnico.",
                    "Reinicie o computador e feche programas desnecessários.",
                    "Anote o código de erro exibido e agende um atendimento técnico.",
                    "Verifique se as saídas de ventilação estão obstruídas. Se persistir, agende atendimento técnico.",
                    ""
                ]
            },
            "Voltar": ""
        }
    },
    "agendamento": {
        "titulo": "HelpBot: Onde é o problema?",
        "opcoes": ["Impressora", "Computador", "Periféricos", "Telefone", "Internet/ Rede"]
    }
}