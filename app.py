from flask import Flask, render_template, request, redirect
import sqlite3
from pathlib import Path

app = Flask(__name__)
BANCO = Path(__file__).with_name('clientes.db')

def conectar():
    return sqlite3.connect(BANCO)

with conectar() as banco:
    banco.execute('CREATE TABLE IF NOT EXISTS clientes (id INTEGER PRIMARY KEY, nome TEXT NOT NULL, telefone TEXT NOT NULL)')

@app.route('/')
def inicio():
    busca = request.args.get('busca', '')
    with conectar() as banco:
        clientes = banco.execute('SELECT * FROM clientes WHERE nome LIKE ? OR telefone LIKE ? ORDER BY id', ('%' + busca + '%', '%' + busca + '%')).fetchall()
    return render_template('index.html', clientes=clientes, busca=busca, editar=None)

@app.route('/salvar', methods=['POST'])
def salvar():
    nome = request.form['nome'].strip()
    telefone = request.form['telefone'].strip()
    id = request.form.get('id')
    if not nome or not telefone:
        return 'Preencha todos os campos.', 400
    with conectar() as banco:
        if id:
            banco.execute('UPDATE clientes SET nome=?, telefone=? WHERE id=?', (nome, telefone, id))
        else:
            banco.execute('INSERT INTO clientes (nome, telefone) VALUES (?, ?)', (nome, telefone))
    return redirect('/')

@app.route('/editar/<int:id>')
def editar(id):
    with conectar() as banco:
        cliente = banco.execute('SELECT * FROM clientes WHERE id=?', (id,)).fetchone()
        clientes = banco.execute('SELECT * FROM clientes ORDER BY id').fetchall()
    if cliente is None:
        return redirect('/')
    return render_template('index.html', clientes=clientes, busca='', editar=cliente)

@app.route('/excluir/<int:id>', methods=['POST'])
def excluir(id):
    with conectar() as banco:
        banco.execute('DELETE FROM clientes WHERE id=?', (id,))
    return redirect('/')

if __name__ == '__main__':
    app.run()
