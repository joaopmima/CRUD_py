import os
import pyodbc

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=192.168.15.23;"
    "DATABASE=BANCO_CRUD;"
    "UID=sa;"
    "PWD=1111;"
)

cursor = conn.cursor()

def votlar_menu():
    print('Deseja retornar ao menu?')
    voltar_menu = input('Se sim digite 1, se não digite 0: ')

    if voltar_menu == '1':
        inicio()
    else:
        print('\nSistema finalizado')
        
def deleta_dados():
    os.system('cls')

    usuario = input('Digite o seu CPF para que possa deletar o seu usuario: ')

    cursor.execute('delete from users where cpf = ?', (usuario)) 

    cunn.commit()

    output = cursor.rowcount > 0

    if output:
        print('Usuario deletado com sucesso.')
    else:
        print('Usuario não encontrado.')

    votlar_menu()

def atualiza_dados():
    os.system('cls')

    reposta = input('''Digite o numero do campo você deseja atualizar?
1. Nome
2. Idade
3. CPF
''')
    
    match reposta:
        case '1':
            identficacao = input('Digite o seu CPF para a identificação: ')
            novo_nome = input('Digite o nome correto: ')

            cursor.execute('update USERS set NOME = ? where CPF = ?', (novo_nome, identficacao))

            conn.commit()

            print('Nome atualizado.')
            cursor.execute('SELECT NOME, IDADE, CPF FROM USERS where cpf = ?', (identficacao))

            usuario = cursor.fetchone()
            print(usuario)

            votlar_menu()

        case '2':
            identficacao = input('Digite o seu CPF para a identificação: ')
            nova_idade = input('Digita a idade correta: ')

            cursor.execute('update USERS set idade = ? where CPF = ?', (nova_idade, identficacao))

            conn.commit()

            print('Idade atualizada.')
            cursor.execute('SELECT NOME, IDADE, CPF FROM USERS where cpf = ?', (identficacao))
            
            usuario = cursor.fetchone()
            print(usuario)

            votlar_menu()

        case '3':
            identficacao = input('Digite o seu CPF atualmente cadastrado para a identificação: ')
            novo_cpf = input('Digite o CPF correto: ')

            cursor.execute('update USERS set CPF = ? where CPF = ?', (novo_cpf, identficacao))

            conn.commit()

            print('CPF atualizado.')
            cursor.execute('SELECT NOME, IDADE, CPF FROM USERS where cpf = ?', (identficacao))

            usuario = cursor.fetchone()
            print(usuario)

            votlar_menu()

def consulta_dados():
    os.system('cls')

    resposta = input('Digite o seu CPF para a consulta do seus dados: ')

    cursor.execute('SELECT NOME, IDADE, CPF FROM USERS where cpf = ?', (resposta))

    usuario = cursor.fetchone()

    if usuario:
        print(usuario)
    else:
        print('Usuario não encontrado')
    
    votlar_menu()
    
def cria_usuario():
    os.system('cls')

    nome = input('Digite o seu nome: ')
    idade = input('\nDigite a sua idade: ')
    cpf = input('\nDigite o seu CPF: ')

    cursor.execute('''
    insert into USERS
    (nome, idade, CPF, DATA_CADASTRO)
    values
    (?, ?, ?, GETDATE())''', 
    (nome, idade, cpf))

    conn.commit()

    print('\nO usuario foi cadastro com sucesso.')
    votlar_menu()

def escolha_opcao(resposta):
    match resposta:
        case '1':
            cria_usuario()
        case '2':
            consulta_dados()
        case '3':
            atualiza_dados()
        case '4': 
            deleta_dados()
        case '5':
            votlar_menu()

def inicio():
    os.system('cls')
    cabecalho = '       CRUD BASICO SEM BD'

    print('-' * 50)
    print(cabecalho)
    print('-' * 50)
    print('\n')

    opcao = '''Digite a opção desejada:

    1. Criar usuario
    2. Consultar dados
    3. Atualizar dados
    4. Deletar usuario
    5. Sair
    
    '''
    resposta = input(opcao)

    escolha_opcao(resposta)

def main():
    os.system('cls')
    inicio()

if __name__ == '__main__':
    main()

