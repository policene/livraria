import shutil
import sqlite3
import os
import pandas as pd
from pathlib import Path

dir_csv = f'{os.getcwd()}\\exports'
dir_backup = f'{os.getcwd()}\\backups'
db_path = f'{os.getcwd()}\\livraria.db'
counter = 1

conn = sqlite3.connect('livraria.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS livros (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT NOT NULL,
        autor TEXT NOT NULL,
        ano_publicacao INTEGER NOT NULL,
        preco FLOAT NOT NULL
    )
''')

def adicionar_livro():
    backup_banco()
    print('-' * 35)
    titulo = input('Insira o título do livro: ')
    autor = input('Insira o nome do autor: ')
    ano_publicacao = input('Insira o ano de publicação: ')
    preco = input('Insira o preço do livro: ')

    sql = 'INSERT into livros (titulo, autor, ano_publicacao, preco) VALUES (?, ?, ?, ?)'
    dados = (titulo, autor, ano_publicacao, preco)

    cursor.execute(sql, dados)
    conn.commit()

def exibir_livros():
    sql = 'SELECT * FROM livros'
    cursor.execute(sql)
    livros = cursor.fetchall()

    if len(livros) > 0:
        for livro in livros:
            print('=' * 20)
            print(f'TÍTULO: {livro[1]}')
            print(f'AUTOR: {livro[2]}')
            print(f'ANO DE LANÇAMENTO: {livro[3]}')
            print(f'PREÇO: {livro[4]}')
    else:
        print('=' * 20)
        print('Nenhum livro foi encontrado.')



def atualizar_preco():
    backup_banco()
    print('=' * 20)
    id = input('Insira o ID do livro a ser atualizado: ')
    preco = input('Insira o novo preço do livro: ')
    sql = 'UPDATE livros SET preco = ? WHERE id = ?'
    dados = (preco, id)
    cursor.execute(sql, dados)
    conn.commit()

def remover_livro():
    backup_banco()
    print('=' * 20)
    id = input('Insira o ID do livro a ser removido: ')
    sql = 'DELETE FROM livros WHERE id = ?'
    cursor.execute(sql, id)
    conn.commit()

def buscar_por_autor():
    print('=' * 20)
    autor = input('Insira o nome do autor do livro a ser procurado: ')
    sql = 'SELECT * FROM livros WHERE autor = ?'
    cursor.execute(sql, autor)
    livros = cursor.fetchall()

    if len(livros) > 0:
        for livro in livros:
            print('=' * 20)
            print(f'TÍTULO: {livro[1]}')
            print(f'AUTOR: {livro[2]}')
            print(f'ANO DE LANÇAMENTO: {livro[3]}')
            print(f'PREÇO: {livro[4]}')
    else:
        print('=' * 20)
        print(f'Nenhum livro do autor {autor} foi encontrado.')

def exportar_csv():
    if not os.path.exists(dir_csv):
        os.mkdir(dir_csv)
    df = pd.read_sql_query('SELECT * FROM livros', conn)
    df.to_csv(f'{dir_csv}\\livros_exportados.csv')

def importar_csv():
    backup_banco()
    df = pd.read_csv(f'{dir_csv}\\livros_exportados.csv')
    for index, row in df.iterrows():
        titulo = row['titulo']
        autor = row['autor']
        ano_lancamento = row['ano_publicacao']
        preco = row['preco']

        dados = (titulo, autor, ano_lancamento, preco)
        sql = 'INSERT INTO livros (titulo, autor, ano_publicacao, preco) VALUES (?, ?, ?, ?)'
        cursor.execute(sql, dados)

def backup_banco():
    global counter
    if not os.path.exists(dir_backup):
        os.mkdir(dir_backup)
    source = Path(db_path)
    destination = Path(f'{dir_backup}\\backup_{counter}.db')
    shutil.copy(source, destination)
    counter += 1

def limpar_backups():
    if not os.path.exists(dir_backup):
        os.mkdir(dir_backup)
    backups = os.listdir(dir_backup)
    backups_completos = [os.path.join(dir_backup, b) for b in backups]
    backups_ordenados = sorted(backups_completos, key=os.path.getmtime)

    if len(backups_ordenados) > 5:
        for backup in backups_ordenados[:5]:
            os.remove(backup)



running = True

while running:
    print('=' * 35)
    print('1. Adicionar novo livro')
    print('2. Exibir todos os livros')
    print('3. Atualizar preço de um livro')
    print('4. Remover um livro')
    print('5. Buscar livros por autor')
    print('6. Exportar dados para CSV')
    print('7. Importar dados de CSV')
    print('8. Fazer backup do banco de dados')
    print('9. Limpar backups antigos')
    print('10. Sair')
    option = input('\nSelecione uma opção: ')

    match option:
        case '1':
            adicionar_livro()
        case '2':
            exibir_livros()
        case '3':
            atualizar_preco()
        case '4':
            remover_livro()
        case '5':
            buscar_por_autor()
        case '6':
            exportar_csv()
        case '7':
            importar_csv()
        case '8':
            backup_banco()
        case '9':
            limpar_backups()
        case '10':
            running = False
            break