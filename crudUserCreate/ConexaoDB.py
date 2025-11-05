import psycopg2
from dotenv import load_dotenv
import os

load_dotenv()

def get_connection():


  try:
      conn = psycopg2.connect(
          dbname = os.getenv("DB_NAME"),
          user = os.getenv("DB_USER"),
          password = os.getenv("DB_PASS"),
          host = os.getenv("DB_HOST"),
          port = os.getenv("DB_PORT")
        )
      return conn
      
  except psycopg2.OperationalError as e:
      print(f"{e}") 
      return None
