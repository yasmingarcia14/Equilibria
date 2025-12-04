from flask import render_template, request, redirect, Blueprint
import psycopg2

def ligar_banco():
    banco = psycopg2.connect(
        host="localhost",
        dbname="BancoEquilibria",
        user="postgres",
        password="senai",
    )
    return banco

bp = Blueprint('contato_bp', __name__)

@bp.get("/contato")
def contato():
    banco = ligar_banco()
    cursor = banco.cursor()

    # busca as pessoas
    cursor.execute("SELECT id_pessoa, nome FROM pessoa ORDER BY nome")
    pessoa = cursor.fetchall()

    # busca as empresas
    cursor.execute("SELECT id_empresa, nome_empresa FROM empresa ORDER BY nome_empresa")
    empresa = cursor.fetchall()

    banco.close()
    return render_template("contato.html", pessoa=pessoa, empresa=empresa)


@bp.route("/contato/enviar", methods=["POST"])
def contato_enviar():
    id_pessoa = request.form.get("id_pessoa")
    email = request.form.get("email")
    telefone = request.form.get("telefone")
    id_empresa = request.form.get("id_empresa")
    assunto = request.form.get("assunto")
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute(
        "INSERT INTO contato (email, telefone,assunto, id_pessoa, id_empresa) VALUES (%s, %s, %s, %s,%s)",
        (email, telefone, assunto, id_pessoa, id_empresa)
    )
    banco.commit()
    banco.close()

    return redirect("/contato")
