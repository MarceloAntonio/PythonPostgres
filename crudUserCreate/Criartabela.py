def CriarTabela(cur,conn):
    sqlScriptChecar = """
    create table if not exists teste(ID SERIAL primary key, Nome Varchar(100),idade INTEGER)
    """
    cur.execute(sqlScriptChecar)
    conn.commit()
    
