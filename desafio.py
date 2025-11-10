
saldo = 0
numero_saques=0
extrato = ""
usuarios=[]
contas=[]
agencia = '001'


def cadastrar_contas():
    global  agencia
    cpf = input("Informe o cpf do usuario ja cadastrado : ")
    conta  = len(contas) +1
    return contas.append({"cpf": cpf, "agencia": agencia, "conta": conta})

def listar_usuarios():
    print("Usuarios cadastrados")
    print(usuarios)

def listar_contas():
    print("Listar Contas")
    print(contas)

def cadastrar_usuarios():
    cpf = input("Informe o cpf: ")
    # if(usuario.cpf in usuarios)
    #     print("Usuario ja cadastrado")

    nome = input("Informe o nome :")
    idade = input("Informe o idade :")
    endereco = input("Informe o endereco :")
    cep = input("Informe CEP :")

    return usuarios.append({"nome":nome, "idade": idade, "cpf": cpf, "endereco": endereco,"cep":cep})



def depositar():
    global saldo
    global extrato

    valor = float(input("Informe o valor do depósito: "))

    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"

    else:
        print("Operação falhou! O valor informado é inválido.")

def sacar():
    global saldo
    global extrato
    global  numero_saques
    valor = float(input("Informe o valor do saque: "))

    excedeu_saldo = valor > saldo

    excedeu_limite = valor > limite

    excedeu_saques = numero_saques >= LIMITE_SAQUES

    if excedeu_saldo:
        print("Operação falhou! Você não tem saldo suficiente.")

    elif excedeu_limite:
        print("Operação falhou! O valor do saque excede o limite.")

    elif excedeu_saques:
        print("Operação falhou! Número máximo de saques excedido.")

    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1

    else:
        print("Operação falhou! O valor informado é inválido.")

def extratoP():
    global saldo
    global extrato
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")

menu = """

[d] Depositar
[s] Sacar
[e] Extrato
[u] Cadastrar Usuario
[q] Sair
[l] Listar Usuarios
[c] Listar Contas

=> """

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

while True:

    opcao = input(menu)

    if opcao == "d":
        depositar()

    elif opcao == "s":
        sacar()

    elif opcao == "e":
         extratoP()

    elif opcao == "u":
         cadastrar_usuarios()

    elif opcao == "c":
        listar_contas()

    elif opcao == "l":
        listar_usuarios()

    elif opcao == "q":
        break
    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")