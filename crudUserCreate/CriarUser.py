from .clear import Clear


def criarUser(cur,conn):
    
    
    nome = input("insira seu nome\n")
    senha = input("insira sua senha\n")
    
    
    
    dados = (nome,senha)
    
   
    scriptSqlCriar = "insert into Users (username, psw) values(%s,%s)"
    cur.execute(scriptSqlCriar,dados);
    conn.commit()
    Clear()
    print(f"Usuario {nome} criado\n\n")
    