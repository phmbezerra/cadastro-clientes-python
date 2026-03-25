import json
from pathlib import Path

DATA_FILE = Path("clientes.json")


def carregar_clientes():
    if DATA_FILE.exists():
        with open(DATA_FILE, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    return []


def salvar_clientes(clientes):
    with open(DATA_FILE, "w", encoding="utf-8") as arquivo:
        json.dump(clientes, arquivo, ensure_ascii=False, indent=2)


def gerar_id(clientes):
    if not clientes:
        return 1
    return max(cliente["id"] for cliente in clientes) + 1


def cadastrar_cliente(clientes):
    nome = input("Nome: ").strip()
    email = input("Email: ").strip()
    telefone = input("Telefone: ").strip()

    cliente = {
        "id": gerar_id(clientes),
        "nome": nome,
        "email": email,
        "telefone": telefone,
    }
    clientes.append(cliente)
    salvar_clientes(clientes)
    print("Cliente cadastrado com sucesso!")


def listar_clientes(clientes):
    if not clientes:
        print("Nenhum cliente cadastrado.")
        return

    print("--- Clientes cadastrados ---")
    for cliente in clientes:
        print(f"ID: {cliente['id']}")
        print(f"Nome: {cliente['nome']}")
        print(f"Email: {cliente['email']}")
        print(f"Telefone: {cliente['telefone']}")
        print("-" * 30)
    print()


def buscar_cliente(clientes):
    termo = input("Digite o nome para buscar: ").strip().lower()
    encontrados = [c for c in clientes if termo in c["nome"].lower()]

    if not encontrados:
        print("Nenhum cliente encontrado.")
        return

    print()
    for cliente in encontrados:
        print(cliente)
    print()


def atualizar_cliente(clientes):
    try:
        cliente_id = int(input("Digite o ID do cliente: "))
    except ValueError:
        print("ID inválido.")
        return

    for cliente in clientes:
        if cliente["id"] == cliente_id:
            novo_nome = input(f"Novo nome ({cliente['nome']}): ").strip()
            novo_email = input(f"Novo email ({cliente['email']}): ").strip()
            novo_telefone = input(f"Novo telefone ({cliente['telefone']}): ").strip()

            if novo_nome:
                cliente["nome"] = novo_nome
            if novo_email:
                cliente["email"] = novo_email
            if novo_telefone:
                cliente["telefone"] = novo_telefone

            salvar_clientes(clientes)
            print("Cliente atualizado com sucesso!")
            " \ "            
            return

    print("Cliente não encontrado.")


def remover_cliente(clientes):
    try:
        cliente_id = int(input("Digite o ID do cliente para remover: "))
    except ValueError:
        print("ID inválido.")
        return

    for cliente in clientes:
        if cliente["id"] == cliente_id:
            clientes.remove(cliente)
            salvar_clientes(clientes)
            print("Cliente removido com sucesso!")
            return

    print("Cliente não encontrado.")


def menu():
    clientes = carregar_clientes()

    while True:
        print("=" * 40)
        print("SISTEMA DE CADASTRO DE CLIENTES")
        print("=" * 40)
        print("1. Cadastrar cliente")
        print("2. Listar clientes")
        print("3. Buscar cliente")
        print("4. Atualizar cliente")
        print("5. Remover cliente")
        print("0. Sair")

        opcao = input("Escolha uma opção: ").strip()
        print()

        if opcao == "1":
            cadastrar_cliente(clientes)
        elif opcao == "2":
            listar_clientes(clientes)
        elif opcao == "3":
            buscar_cliente(clientes)
        elif opcao == "4":
            atualizar_cliente(clientes)
        elif opcao == "5":
            remover_cliente(clientes)
        elif opcao == "0":
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()
