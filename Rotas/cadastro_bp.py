from flask import render_template, request, redirect,Blueprint
import psycopg2

def ligar_banco():
    banco = psycopg2.connect(
        host="localhost",
        dbname="BancoEquilibria",
        user="postgres",
        password="senai",
    )
    return banco

bp = Blueprint('cadastro_bp', __name__)


@bp.get("/cadastro")
def pessoa():
    return render_template("cadastro.html")

@bp.route("/cadastro/cadastrar", methods=["GET", "POST"])
def pessoa_cadastrar():
    if request.method == "POST":
        nome = request.form["nome"]
        sobrenome = request.form["sobrenome"]
        cpf = request.form["cpf"]
        email = request.form["email"]
        banco = ligar_banco()
        cursor = banco.cursor()
        cursor.execute(
            "INSERT INTO pessoa (nome, sobrenome, cpf, email) VALUES (%s, %s, %s, %s)",
            (nome, sobrenome, cpf, email),
        )
        banco.commit()
        banco.close()

        return render_template("cadastroempresa.html")

    return render_template("cadastro.html")

@bp.route("/cadastro/exibir")
def listar_cadastros():
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute("SELECT * FROM pessoa")
    pessoas = cursor.fetchall()
    print(pessoas)
    cursor.close()
    return render_template("exibir_cadastros.html", pessoas=pessoas)

@bp.route("/cadastro/excluir/<int:id_pessoa>", methods=["DELETE", "POST"])
def pessoas_excluir(id_pessoa):
    banco = ligar_banco()
    cursor = banco.cursor()

    # exclui primeiro os contatos
    cursor.execute("DELETE FROM contato WHERE id_pessoa = %s", (id_pessoa,))

    # exclui a pessoa
    cursor.execute("DELETE FROM pessoa WHERE id_pessoa = %s", (id_pessoa,))

    banco.commit()
    banco.close()
    return redirect("/cadastro/exibir")


@bp.route("/cadastro/editar/<int:id_pessoa>", methods=["GET","POST"])
def form_editar_pessoa(id_pessoa):
    if request.method == "GET":
        banco = ligar_banco()
        cursor = banco.cursor()
        cursor.execute(
            "SELECT id_pessoa, nome, sobrenome, cpf, email FROM pessoa WHERE id_pessoa = %s",
            (id_pessoa,)
        )
        pessoa = cursor.fetchone()
        cursor.close()
        banco.close()

        return render_template("editar_cadastro.html", pessoa=pessoa)
    elif request.method == "POST":
        nome = request.form["nome"]
        sobrenome = request.form["sobrenome"]
        cpf = request.form["cpf"]
        email = request.form["email"]

        banco = ligar_banco()
        cursor = banco.cursor()
        cursor.execute(
            """
            UPDATE pessoa
            SET nome = %s, sobrenome = %s, cpf = %s, email = %s
            WHERE id_pessoa = %s
            """,
            (nome, sobrenome, cpf, email, id_pessoa)
        )
        banco.commit()
        cursor.close()
        banco.close()

        return redirect("/cadastro/exibir")

