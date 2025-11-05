from crudUserCreate.ConexaoDB import get_connection
from crudUserCreate.clear import Clear
from getpass import getpass


conn = get_connection()
cur = conn.cursor()




def login():
  Clear()
  username = input("Digite seu usuário: ")
  psw = getpass("Digite sua senha: ")

  scriptConsultaDeLogin = f"""
  SELECT psw
  FROM Users
  WHERE username = '{username}'
  """
  cur.execute(scriptConsultaDeLogin)
  dados = cur.fetchone()
  
  dados = dados[0]
  if dados == psw:
    print("Senha certa")
  else:
    print("Senha errada")






login()
