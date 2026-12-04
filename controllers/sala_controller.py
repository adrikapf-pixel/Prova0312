# Controller de PAGINAS - todas as rotas daqui respondem HTML ou
# redirecionamento.

<<<<<<< HEAD
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from models.sala import Sala
from dao.sala_dao import SalaDAO

=======
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask import session
from models.sala import Sala
from dao.sala_dao import SalaDAO

sala_bp = Blueprint("sala", __name__)
@sala_bp.before_request
def proteger_rotas():
    if "usuario_id" not in session:  # mesma chave usada no login
        flash("Você precisa estar logado para acessar esta página.")
        return redirect(url_for("auth.login"))



>>>>>>> 95c7858c342e820c03c6c11c7a527348af77dacd
# ===== ITEM 5 ========================================================
# Hoje qualquer pessoa abre as paginas deste Blueprint sem entrar no
# sistema. Escreva aqui a protecao, em um ponto so.
# =====================================================================
sala_bp = Blueprint("sala", __name__)
<<<<<<< HEAD

@sala_bp.before_request
def proteger_rotas():
    if "usuario_id" not in session:
=======
@sala_bp.before_request
def proteger_rotas():
    if "usuario_id" not in session:  # mesma chave usada no login
>>>>>>> 95c7858c342e820c03c6c11c7a527348af77dacd
        flash("Você precisa estar logado para acessar esta página.")
        return redirect(url_for("auth.login"))


# Listagem (GET) e cadastro (POST) na mesma rota
@sala_bp.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        sala = Sala(
            nome=request.form["nome"],
            bloco=request.form["bloco"],
            capacidade=request.form["capacidade"]
        )
        SalaDAO.salvar(sala)
        flash("Sala cadastrada.")
        return redirect(url_for("sala.index"))

    # ===== ITEM 3 ====================================================
    # Conte aqui, na SESSAO, quantas vezes esta pessoa abriu a listagem.
    # A chave deve se chamar "acessos". O template ja exibe o valor.
    # =================================================================
<<<<<<< HEAD
    acessos = session.get("acessos", 0)
    acessos += 1
    session["acessos"] = acessos
    return render_template("index.html", salas=SalaDAO.listar())


# Edicao - GET mostra o formulario preenchido

# ===== ITEM 4 ====================================================
# O formulario de edicao e enviado para esta rota por POST, mas nada
# e gravado. Trate aqui o envio: grave a alteracao e volte a listagem.
# =================================================================
@sala_bp.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    sala = SalaDAO.buscar_por_id(id)
=======
    acessos = session.get("acessos", 0)  # Pega atual ou inicia em 0
    acessos += 1                         # Soma 1
    session["acessos"] = acessos       # Atualiza a sessão
    return render_template("index.html", salas=SalaDAO.listar())



# Edicao - GET mostra o formulario preenchido
@sala_bp.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    sala = SalaDAO.buscar_por_id(id)

    # ===== ITEM 4 ====================================================
    # O formulario de edicao e enviado para esta rota por POST, mas nada
    # e gravado. Trate aqui o envio: grave a alteracao e volte a listagem.
    # =================================================================
    @sala_bp.route("/editar/<int:id>", methods=["GET", "POST"])
    def editar(id):
     sala = SalaDAO.buscar_por_id(id)

>>>>>>> 95c7858c342e820c03c6c11c7a527348af77dacd
    if request.method == "POST":
        sala.nome = request.form["nome"]
        sala.bloco = request.form["bloco"]
        sala.capacidade = request.form["capacidade"]
<<<<<<< HEAD
        SalaDAO.salvar(sala)  # salva as alterações
        flash("Sala atualizada.")
        return redirect(url_for("sala.index"))
    # Caso método GET, mostra a página de edição com formulário preenchido
    return render_template("editar.html", sala=sala)
=======

        SalaDAO.salvar(sala)

        flash("Sala atualizada.")
        return redirect(url_for("sala.index"))

        return render_template("editar.html", sala=sala)
>>>>>>> 95c7858c342e820c03c6c11c7a527348af77dacd


# Exclusao
@sala_bp.route("/excluir/<int:id>", methods=["POST"])
def excluir(id):
    sala = SalaDAO.buscar_por_id(id)
    SalaDAO.excluir(sala)
    flash("Sala excluida.")
    return redirect(url_for("sala.index"))
