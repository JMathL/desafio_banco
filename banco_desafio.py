import textwrap

def menu():
    menu = """
    ===================== MENU =====================
    [1] - Sacar
    [2] - Depositar
    [3] - Extrato
    [4] - Criar Usuário
    [5] - Criar Conta Corrente
    [6] - Sair
    =================================================
    => """
    return input(textwrap.dedent(menu))

def saque(valor_atual, valor, extrato, num_saque):
    if valor > 0:
        if valor_atual >= valor:
            valor_atual -= valor
            num_saque += 1
            extrato += 1
            print("Saque realizado com sucesso!")
        else:
            print("Saldo insuficiente, favor, depositar")
    else:
        print("Operação falhou! O valor informado é inválido.")
    return valor_atual, extrato, num_saque

def deposito(valor_atual, valor, extrato, num_deposito, /):
    if valor > 0: 
        valor_atual += valor
        num_deposito += 1
        extrato += 1
        print("Valor depositado com sucesso!")
    else:
        print("Operação falhou! O valor informado é inválido.")    
    return valor_atual, extrato, num_deposito

def extrato(valor_atual, num_extratos, num_saque, num_deposito):
    num_extratos += 1
    print(f"""Número de extrato: {num_extratos}
              Número total de extratos: {num_extratos}
              Número de saques: {num_saque}
              Número de depósitos: {num_deposito}
              Seu saldo atual é de R$ {valor_atual:.2f}""")
    return num_extratos

def criar_usuario(nome, cpf, data_nasc, endereco):
    usuario = {
        "nome": nome,
        "cpf": cpf,
        "data_nasc": data_nasc,
        "endereco": endereco
    }
    return usuario

def criar_conta_corrente(agencia, numero_conta, usuario):
    conta = {
        "agencia": agencia,
        "numero_conta": numero_conta,
        "usuario": usuario,
        "saldo": 0,
        "saques": 0,
        "depositos": 0,
        "extratos": 0
    }
    return conta

def main():
    num_saque = 0
    num_deposito = 0
    num_extratos = 0
    valor_atual = 0
    usuario = None
    conta = "0000.0000-0"
    
    while True:
        opcao = menu()
        
        if opcao == '1':
            valor_saque = float(input("Digite o valor do saque: R$ "))
            valor_atual, num_extratos, num_saque = saque(valor_atual, valor_saque, num_extratos, num_saque)
        elif opcao == '2':
            valor_deposito = float(input("Digite o valor do depósito: R$ "))
            valor_atual, num_extratos, num_deposito = deposito(valor_atual, valor_deposito, num_extratos, num_deposito)
        elif opcao == '3':
            num_extratos = extrato(valor_atual, num_extratos, num_saque, num_deposito)
        elif opcao == '4':
            nome = input("Nome completo: ")
            cpf = input("CPF (somente números): ")
            data_nasc = input("Data de nascimento (DD/MM/AAAA): ")
            endereco = input("Endereço (logradouro, número - bairro - cidade/sigla estado): ")
            usuario = criar_usuario(nome, cpf, data_nasc, endereco)
            print("Usuário criado com sucesso!")
        elif opcao == '5':
            agencia = "0001"
            numero_conta = input("Número da conta: ")
            conta = criar_conta_corrente(agencia, numero_conta, usuario)
            print("Conta corrente criada com sucesso!")        
        elif opcao == '6':
            print("Obrigado por usar nosso sistema bancário!")
            break
        else:
            print("Opção inválida! Tente novamente.")

main()