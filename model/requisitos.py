from database.conexao import conectar

def resgatar_req():
    conexao, cursor = conectar()
    cursor.execute("SELECT cod_requisito, descricao, nivel, valor, situacao from tb_requisitos")
    req = cursor.fetchall()
    conexao.close()
    
    return req

def deletar_req(cod):
    try:
        conexao, cursor = conectar()
        cursor.execute("DELETE FROM tb_requisitos WHERE cod_requisito = %s", (cod,))
        conexao.commit()
        conexao.close()

        return True
    
    except:
        return False
    
def status(cod, situacao):
    
    try:
        conexao, cursor = conectar()
        status_atual = "Resolvido" if situacao == "Pendente" else "Pendente"
        cursor.execute("UPDATE tb_requisitos SET situacao = %s WHERE cod_requisito = %s", (status_atual, cod))
        conexao.commit()
        conexao.close()

        return True
    
    except:
        return False