from .clear import Clear


def criarUser(cur,conn):
    
    
    nome = input("insira seu nome\n")
    idade = input("insira sua idade\n")
    idadeNum = float(idade)
    
    
    dados = (nome,idadeNum)
    
   
    scriptSqlCriar = "insert into teste (Nome, idade) values(%s,%s)"
    cur.execute(scriptSqlCriar,dados);
    conn.commit()
    Clear()
    print(f"Usuario {nome} criado\n\n")
    