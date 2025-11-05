def CriarTabela(cur,conn):
    sqlScriptChecar = """
    create table if not exists Users(ID SERIAL primary key, username Varchar(100), psw Varchar(100))
    """
    cur.execute(sqlScriptChecar)
    conn.commit()
    
