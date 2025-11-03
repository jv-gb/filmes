from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configuração do banco de dados SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///usuarios.db'
db = SQLAlchemy(app)

# Modelo
class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100))
    email = db.Column(db.String(100))
    senha = db.Column(db.String(100))
    genero_preferido = db.Column(db.String(100))
    idade = db.Column(db.Integer)


# Criação das tabelas
with app.app_context():
    db.create_all()

# ----- CRUD -----

# CREATE (form + envio)
@app.route('/adicionar', methods=['GET', 'POST'])
def adicionar():
    if request.method == 'POST':
        novo = Usuario(
            nome=request.form['nome'],
            email=request.form['email'],
            senha=request.form['senha'],
            genero_preferido=request.form['genero_preferido'],
            idade=request.form['idade']
        )
        db.session.add(novo)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('adicionar.html')

# UPDATE
@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    usuario = Usuario.query.get(id)
    if request.method == 'POST':
        usuario.nome = request.form['nome']
        usuario.email = request.form['email']
        usuario.senha = request.form['senha']
        usuario.genero_preferido = request.form['genero_preferido']
        usuario.idade = request.form['idade']
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('editar.html', usuario=usuario)

# READ
@app.route('/')
def index():
    usuarios = Usuario.query.all()
    return render_template('index.html', usuarios=usuarios)

# DELETE
@app.route('/deletar/<int:id>')
def deletar(id):
    usuario = Usuario.query.get(id)
    db.session.delete(usuario)
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
