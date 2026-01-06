from datetime import datetime

class Cliente:
    def __init__(self, usuario, senha):
        self.usuario = usuario
        self.senha = senha
        self.viagens = []

    def comprar_viagem(self, destino, data):
        try:
            data_formatada = datetime.strptime(data, "%d/%m/%Y")
            self.viagens.append({
                "destino": destino,
                "data": data_formatada
            })
            print("Viagem comprada com sucesso!")
        except ValueError:
            print("Data inválida. Use o formato dd/mm/aaaa.")

    def cancelar_viagem(self, indice):
        if self.viagens:
            viagem = self.viagens.pop(indice)
            print(f"Viagem para {viagem['destino']} cancelada.")
        else:
            print("Viagem inválida.")

    def atualizar_data(self,indice, nova_data):
        if self.viagens:
            try:
                nova_data_formatada = datetime.strptime(nova_data, "%d/%m/%Y")
                self.viagens[indice]["data"] = nova_data_formatada
                print("Data da viagem atualizada com sucesso!")
            except ValueError:
                print("Data inválida.")
        else:
            print("Viagem inválida.")

    def listar_viagens(self):
        if not self.viagens:
            print("Nenhuma viagem cadastrada.")
            return

        for i, viagem in enumerate(self.viagens):
            print(f"{i} - Destino: {viagem['destino']} | "
                  f"Data: {viagem['data'].strftime('%d/%m/%Y')}")

class AgenciaDeViagens:
    def __init__(self):
        self.clientes = {}

    def cadastrar_cliente(self, usuario, senha):
        self.clientes[usuario] = Cliente(usuario, senha)

    def login(self, usuario, senha):
        cliente = self.clientes.get(usuario)
        if cliente and cliente.senha == senha:
            print("Login realizado com sucesso!")
            return cliente
        print("Usuário ou senha incorretos.")
        return None

agencia = AgenciaDeViagens()
agencia.cadastrar_cliente("cliente", "123")  

cliente_logado = None

while True:
    if not cliente_logado:
        print("\n1 - Login\n2 - Cadastrar\n0 - Sair")
        opcao = input("Escolha: ")

        if opcao == "1":
            usuario = input("Usuário: ")
            senha = input("Senha: ")
            cliente_logado = agencia.login(usuario, senha)
        elif opcao == "2":
            usuario = input(" Novo Usuário: ")
            senha = input("Nova Senha: ")
            cliente_logado = agencia.cadastrar_cliente(usuario, senha)
        elif opcao == "0":
            print("Encerrando sistema...")
            break
    else:
        print("""
1 - Comprar Viagem
2 - Cancelar Viagem
3 - Atualizar Data da Viagem
4 - Listar Viagens
5 - Logout
""")
        opcao = input("Escolha: ")

        if opcao == "1":
            destino = input("Destino: ")
            data = input("Data (dd/mm/aaaa): ")
            cliente_logado.comprar_viagem(destino, data)

        elif opcao == "2":
            cliente_logado.listar_viagens()
            indice = int(input("Número da viagem: "))
            cliente_logado.cancelar_viagem(indice)

        elif opcao == "3":
            cliente_logado.listar_viagens()
            indice = int(input("Número da viagem: "))
            nova_data = input("Nova data (dd/mm/aaaa): ")
            cliente_logado.atualizar_data(indice,nova_data)


        elif opcao == "4":
            cliente_logado.listar_viagens()

        elif opcao == "5":
            cliente_logado = None