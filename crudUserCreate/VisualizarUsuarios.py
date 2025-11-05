from tabulate import tabulate

def VisualizarUsuarios(cur):
    scriptSqlVisualizar = "SELECT ID,Nome, idade FROM teste"
    cur.execute(scriptSqlVisualizar)
    rows = cur.fetchall()
    colnames = [desc[0] for desc in cur.description]
    print(tabulate(rows, headers=colnames, tablefmt="grid"))
    print("\n")