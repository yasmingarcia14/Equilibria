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

bp = Blueprint('cadastroempresa_bp', __name__)


@bp.get("/cadastroempresa")
def empresas():
    return render_template("cadastroempresa.html")

@bp.route("/cadastro_empresa/cadastrar", methods=["POST"])
def empresa_cadastrar():
    if request.method == "POST":
        nome_empresa = request.form["nome_empresa"]
        cnpj = request.form["cnpj"]
        razao_social = request.form["razao_social"]
        nome_fantasia = request.form["nome_fantasia"]
        setor = request.form["setor"]
        telefone_comercial = request.form["telefone_comercial"]
        email_corporativo = request.form["email_corporativo"]
        site_empresa = request.form["site_empresa"]
        rua = request.form["rua"]
        numero = request.form["numero"]
        bairro = request.form["bairro"]
        cidade = request.form["cidade"]
        estado = request.form["estado"]
        cep = request.form["cep"]
        banco = ligar_banco()
        cursor = banco.cursor()
        cursor.execute(
            "INSERT INTO empresa (nome_empresa, cnpj, razao_social, nome_fantasia, setor, telefone_comercial,"
            "email_corporativo, site_empresa, rua, numero, bairro, cidade, estado, cep) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)",
            (nome_empresa, cnpj, razao_social, nome_fantasia, setor, telefone_comercial, email_corporativo, site_empresa, rua, numero, bairro, cidade, estado, cep),
        )
        banco.commit()
        banco.close()
    return render_template("index.html")