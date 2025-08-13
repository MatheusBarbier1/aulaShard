from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DB_SALGADOS = 'cardapio_salgados.db'
DB_SOBREMESAS = 'cardapio_sobremesas.db'

# --- Funções de Conexão e Inicialização do Banco de Dados ---
def get_salgados_db_connection():
    conn = sqlite3.connect(DB_SALGADOS)
    conn.row_factory = sqlite3.Row
    return conn

def get_sobremesas_db_connection():
    conn = sqlite3.connect(DB_SOBREMESAS)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    # Inicializa o banco de salgados
    conn_salgados = get_salgados_db_connection()
    cursor_salgados = conn_salgados.cursor()
    cursor_salgados.execute('''
        CREATE TABLE IF NOT EXISTS pratos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL
        )
    ''')
    conn_salgados.commit()
    conn_salgados.close()

    # Inicializa o banco de sobremesas
    conn_sobremesas = get_sobremesas_db_connection()
    cursor_sobremesas = conn_sobremesas.cursor()
    cursor_sobremesas.execute('''
        CREATE TABLE IF NOT EXISTS sobremesas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL
        )
    ''')
    conn_sobremesas.commit()
    conn_sobremesas.close()



# --- Funções CRUD Pratos Salgados ---
def criar_prato_db(nome):
    conn = get_salgados_db_connection()
    conn.execute("INSERT INTO pratos (nome) VALUES (?)", (nome,))
    conn.commit()
    conn.close()

def ler_pratos_db():
    conn = get_salgados_db_connection()
    pratos_db = conn.execute("SELECT * FROM pratos").fetchall()
    conn.close()
    return pratos_db

def atualizar_prato_db(prato_id, novo_nome):
    conn = get_salgados_db_connection()
    conn.execute("UPDATE pratos SET nome = ? WHERE id = ?", (novo_nome, prato_id))
    conn.commit()
    conn.close()

def deletar_prato_db(prato_id):
    conn = get_salgados_db_connection()
    conn.execute("DELETE FROM pratos WHERE id = ?", (prato_id,))
    conn.commit()
    conn.close()

# --- Funções CRUD para SOBREMESAS ---
def criar_sobremesa_db(nome):
    conn = get_sobremesas_db_connection()
    conn.execute("INSERT INTO sobremesas (nome) VALUES (?)", (nome,))
    conn.commit() 
    conn.close()

def ler_sobremesas_db():
    conn = get_sobremesas_db_connection()
    sobremesas_db = conn.execute("SELECT * FROM sobremesas").fetchall()
    conn.close()
    return sobremesas_db

def atualizar_sobremesa_db(sobremesa_id, novo_nome):
    conn = get_sobremesas_db_connection()
    conn.execute("UPDATE sobremesas SET nome = ? WHERE id = ?", (novo_nome, sobremesa_id))
    conn.commit()
    conn.close()

def deletar_sobremesa_db(sobremesa_id):
    conn = get_sobremesas_db_connection()
    conn.execute("DELETE FROM sobremesas WHERE id = ?", (sobremesa_id,))
    conn.commit()
    conn.close()


# --- Rotas Web (agora usando as funções do banco de dados) ---
@app.route('/')
def index():
    pratos = ler_pratos_db()
    return render_template('index.html', pratos=pratos)

@app.route('/criar', methods=['POST'])
def criar():
    nome = request.form.get('nome_prato')
    if nome:
        criar_prato_db(nome)
    return redirect(url_for('index'))

@app.route('/atualizar/<int:prato_id>', methods=['POST'])
def atualizar(prato_id):
    novo_nome = request.form.get('novo_nome_prato')
    if novo_nome:
        atualizar_prato_db(prato_id, novo_nome)
    return redirect(url_for('index'))

@app.route('/deletar/<int:prato_id>', methods=['POST'])
def deletar(prato_id):
    deletar_prato_db(prato_id)
    return redirect(url_for('index'))

    # --- Novas Rotas para SOBREMESAS ---

@app.route('/sobremesas')
def sobremesas_index():
    sobremesas = ler_sobremesas_db()
    return render_template('sobremesas.html', sobremesas=sobremesas)

@app.route('/sobremesas/criar', methods=['POST'])
def criar_sobremesa():
    nome = request.form.get('nome_sobremesa')
    if nome:
        criar_sobremesa_db(nome)
    return redirect(url_for('sobremesas_index'))

@app.route('/sobremesas/atualizar/<int:sobremesa_id>', methods=['POST'])
def atualizar_sobremesa(sobremesa_id):
    novo_nome = request.form.get('novo_nome_sobremesa')
    if novo_nome:
        atualizar_sobremesa_db(sobremesa_id, novo_nome)
    return redirect(url_for('sobremesas_index'))

@app.route('/sobremesas/deletar/<int:sobremesa_id>', methods=['POST'])
def deletar_sobremesa(sobremesa_id):
    deletar_sobremesa_db(sobremesa_id)
    return redirect(url_for('sobremesas_index'))

# --- Inicialização da Aplicação ---
if __name__ == '__main__':
    init_db()  # Garante que a tabela exista antes de iniciar o servidor
    app.run(debug=True)