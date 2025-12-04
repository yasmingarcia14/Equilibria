from flask import Flask,render_template
import psycopg2
from equilibria.Rotas import cadastro_bp, cadastroempresa_bp, contato_bp


def ligar_banco():
    banco = psycopg2.connect(
        host="localhost",
        dbname="BancoEquilibria",
        user="postgres",
        password="senai",
    )
    return banco

app = Flask(__name__)
app.register_blueprint(cadastro_bp.bp)

app.register_blueprint(cadastroempresa_bp.bp)

app.register_blueprint(contato_bp.bp)


@app.route('/')
def home():
        return render_template('index.html')

@app.route('/servicos')
def servicos():
        return render_template('servico.html')

@app.route('/feedback')
def feedback():
        return render_template('feedback.html')

@app.route('/curso')
def curso():
        return render_template('curso.html')

@app.route('/curso2')
def curso2():
        return render_template('curso2.html')

@app.route('/curso3')
def curso3():
        return render_template('curso3.html')


if __name__ == '__main__':
    app.run()

