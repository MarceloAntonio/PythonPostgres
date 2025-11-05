from crudUserCreate.removerUsuario import RemoverUsaurio
from crudUserCreate.VisualizarUsuarios import VisualizarUsuarios
from crudUserCreate.CriarUser import criarUser
from crudUserCreate.Criartabela import CriarTabela
from crudUserCreate.ConexaoDB import get_connection
from crudUserCreate.clear import Clear



    


conn = get_connection()

cur = conn.cursor()





Clear()
CriarTabela(cur,conn)
while(True):
    escolha = input("[1] - Adicionar usuário \n[2] - Ver usuários craidos \n[3] - Remover usuário\n[4] - Sair\n\n:")
    match escolha:
      case "1":
        Clear()
        criarUser(cur, conn)
      case "2":
        Clear()
        VisualizarUsuarios(cur)
      case "3":
        Clear()
        RemoverUsaurio(cur, conn)
      case "4":
        Clear()
        print("\nFechando")
        conn.close()
        break
      case _:
        Clear()
        print("Opção invalida")
cur.close()
conn.close()
      

