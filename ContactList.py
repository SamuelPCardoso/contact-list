def mostrar_menu():
    print("\nAgenda de Contatos")
    print("\nMenu:")
    print("1. Adicionar contato")
    print("2. Listar contatos")
    print("3. Editar contato")
    print("4. Marcar/Desmarcar contato como favorito")
    print("5. Listar contatos favoritos")
    print("6. Apagar contato")
    print("7. Sair da agenda")

def solicitar_dados_contato():

    print("\nDigite os dados do contato...")

    nome_contato = input("Nome: ").strip()

    while not nome_contato:
        print("O nome é obrigatório.")
        nome_contato = input("Nome: ").strip()
    
    telefone_contato = input("Telefone: ").strip()
    email_contato = input("E-mail: ").strip()
    return nome_contato, telefone_contato, email_contato

def obter_indice_contato(contatos, mensagem):

    try:
        indice = int(input(mensagem))
    except ValueError:
        print("\nDigite um valor válido!")
        return None
    
    indice_real = indice - 1

    if indice_real < 0 or indice_real >= len(contatos):
        print("\nNúmero de contato inválido!")
        return None
    
    return indice_real

def adicionar_contato(contatos, nome, telefone, email):

    contato = {
        "nome": nome,
        "telefone": telefone,
        "email": email,
        "favorito": False
    }
    contatos.append(contato)

def listar_contatos(contatos):
    print("\nLista de contatos...")

    if not contatos:
        print("\nNenhum contato registrado!")
        return

    for indice, contato in enumerate(contatos, start=1):
        if contato["favorito"] == True:
            favorito = "★"
        else:
            favorito = " "
        
        print(f"{indice}. [{favorito}] "
              f"Nome: {contato['nome']} | "
              f"Telefone: {contato['telefone']} | "
              f"E-mail: {contato['email']}"
              )

def editar_contato(contatos):

    if not contatos:
        print("\nNenhum contato registrado para editar!")
        return
    
    listar_contatos(contatos)

    indice_real = obter_indice_contato(contatos, "\nSelecione o número do contato que deseja editar: ")

    if indice_real is None:
        return
    
    contato = contatos[indice_real]

    print("\nDigite os novos dados. Deixe em branco para manter o valor atual.")

    novo_nome = input(f"Novo nome ({contato['nome']}): ").strip()
    novo_telefone = input(f"Novo telefone ({contato['telefone']}): ").strip()
    novo_email = input(f"Novo e-mail ({contato['email']}): ").strip()

    if novo_nome:
        contato["nome"] = novo_nome

    if novo_telefone:
        contato["telefone"] = novo_telefone

    if novo_email:
        contato["email"] = novo_email

    print("\nContato atualizado com sucesso!")

def marcar_desmarcar_favorito(contatos):

    if not contatos:
        print("\nNenhum contato registrado para favoritar!")
        return
    
    listar_contatos(contatos)

    indice_real = obter_indice_contato(contatos, "\nSelecione o número do contato que deseja favoritar ou remover dos favoritos: ")

    if indice_real is None:
        return
        
    contato = contatos[indice_real]

    if contato["favorito"] == True:
        contato["favorito"] = False
        print(f"Contato {contato['nome']} removido dos favoritos!")
    else:
        contato["favorito"] = True
        print(f"Contato {contato['nome']} adicionado aos favoritos!") 

def listar_favoritos(contatos):

    if not contatos:
        print("\nNenhum contato registrado!")
        return
    
    contato_favorito = False

    print("\nLista de contatos favoritos...")

    contador = 1

    for contato in contatos:
        if contato["favorito"] == True:
            contato_favorito = True
            print(f"{contador}. [★] "
                  f"Nome: {contato['nome']} | "
                  f"Telefone: {contato['telefone']} | "
                  f"E-mail: {contato['email']}"
                  )
            
            contador += 1
            
    if contato_favorito == False:
        print("Nenhum contato favorito!")

def apagar_contato(contatos):

    if not contatos:
        print("\nNenhum contato registrado!")
        return
    
    listar_contatos(contatos)

    indice_real = obter_indice_contato(contatos, "\nSelecione o número do contato que deseja apagar: ")

    if indice_real is None:
        return
        
    contato_removido = contatos.pop(indice_real)
    print(f"\nContato {contato_removido['nome']} removido com sucesso!")

contatos = []

while True:
    mostrar_menu()
    opcao = input("\nEscolha uma das opções acima: ").strip()
 
    if opcao == "1":
        nome, telefone, email = solicitar_dados_contato()
        adicionar_contato(contatos, nome, telefone, email)
        print("\nContato adicionado com sucesso!")

    elif opcao == "2":
        listar_contatos(contatos)
        
    elif opcao == "3":
        editar_contato(contatos)

    elif opcao == "4":
        marcar_desmarcar_favorito(contatos)

    elif opcao == "5":
        listar_favoritos(contatos)
    
    elif opcao == "6":
        apagar_contato(contatos)

    elif opcao == "7":
        print("\nPrograma finalizado! Até logo!")
        break

    else:
        print("Opção inválida!")