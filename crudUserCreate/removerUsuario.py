from tabulate import tabulate
from .clear import Clear

def RemoverUsaurio(cur,conn):
    scriptSqlVisualizar = "SELECT ID,Nome, idade FROM teste"
    cur.execute(scriptSqlVisualizar)
    rows = cur.fetchall()
    colnames = [desc[0] for desc in cur.description]
    print(tabulate(rows, headers=colnames, tablefmt="grid"))
    print("\n")
    
    
    userDeletado = input("Qual usuário deseja deletar (Digite o ID do usuário)\n")
    scriptSqlVerUserID = f"SELECT Nome From teste where ID = {userDeletado}"
    cur.execute(scriptSqlVerUserID)
    resultado = cur.fetchone()
    if not resultado:
        Clear()
        print(f"\n\nO user com ID {userDeletado} não foi encontrado\n\n")
        return
        
        
    (nomeUser,) = resultado  # ← desempacota direto da tupla
    
    scriptSqlDeletar = f"delete From teste where ID = '{userDeletado}'"
    cur.execute(scriptSqlDeletar)
    conn.commit()
    Clear()
    print(f"\n\n{nomeUser} foi apagado com sucesso\n\n")
    
        
        
    
    
    