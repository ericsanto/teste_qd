from db.database import Database
from validate.validate import Validate
from app.app import App
import pandas as pd

validate = Validate()

db = Database(
    host="localhost",
    user="root",
    password="mysqlPW",
    database=""
)



db.connect()

db.run_sql_file("./db/sql/setup.sql")

excel_file = pd.ExcelFile('Teste_engenharia.xlsx')

#chave tem o valor da aba do arquivo
#valor tem o nome da tabela no banco de dados
mapeamento_tabelas = {
    'Usuario': 'usuario',
    'Municipio': 'municipio',
    'Place': 'place',
    'Pedido': 'pedido'
}

app = App(mapeamento_tabelas, excel_file, validate, db)

app.proccess()


db.close()