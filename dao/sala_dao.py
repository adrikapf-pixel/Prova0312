# DAO - concentra o acesso aos dados de Sala.

from extensions import db
from models.sala import Sala


class SalaDAO:

    # CREATE
<<<<<<< HEAD
   class SalaDAO:

    # CREATE
    @staticmethod
    def salvar(sala):
        db.session.add(sala)
        db.session.commit()

    # READ (todos)
    @staticmethod
    def listar():
        return Sala.query.all()
    from extensions import db
from models.sala import Sala

class SalaDAO:
=======
>>>>>>> 95c7858c342e820c03c6c11c7a527348af77dacd
    @staticmethod
    def salvar(sala):
        db.session.add(sala)
        db.session.commit()

<<<<<<< HEAD
=======
          # READ (todos)
>>>>>>> 95c7858c342e820c03c6c11c7a527348af77dacd
    @staticmethod
    def listar():
        return Sala.query.all()

<<<<<<< HEAD
    @staticmethod
    def buscar_por_id(id):
        return Sala.query.get(id)

    @staticmethod
    def atualizar(sala, nome, bloco, capacidade):
        sala.nome = nome
        sala.bloco = bloco
        sala.capacidade = capacidade
        db.session.commit()

    @staticmethod
    def excluir(sala):
        db.session.delete(sala)
        db.session.commit()


    # READ (um)
=======
    # READ (um) - devolve o objeto ou None
>>>>>>> 95c7858c342e820c03c6c11c7a527348af77dacd
    @staticmethod
    def buscar_por_id(id):
        return Sala.query.get(id)

    # UPDATE
    @staticmethod
    def atualizar(sala, nome, bloco, capacidade):
        sala.nome = nome
        sala.bloco = bloco
        sala.capacidade = capacidade
        db.session.commit()

    # DELETE
    @staticmethod
    def excluir(sala):
        db.session.delete(sala)
        db.session.commit()
