from database.conexao import conectar
from flask import session

def cadastrar_requisitos(desc, nivel, valor):
    try:
        conexao, cursor = conectar()
        cursor.execute("INSERT INTO tb_requisitos(descricao, nivel, valor, situacao) VALUES(%s,%s,%s,%s)", (desc,nivel,valor,"Pendente",))
        conexao.commit()
        conexao.close()

        return True
    
    except:
        session['mensagem_erro'] = "Alguns dos valores está errado"
        
        return False
