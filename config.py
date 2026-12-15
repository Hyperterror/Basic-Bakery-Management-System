import os
from dotenv import load_dotenv
load_dotenv()

class config:
  DB_Host = os.getenv("DB_Host")
  DB_User = os.getenv("DB_User")
  DB_Password = os.getenv("DB_Password")
