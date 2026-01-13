import pandas as pd
from models.user import User
from models.municipality import Municipality
from models.place import Place
from models.order import Order
import re


class App:
    def __init__(self, tables_mapping:dict, excel_file, validate, db):
        self.__tables_mapping = tables_mapping
        self.__excel_file = excel_file
        self.__validate = validate
        self.__db = db
        self.__qtd_proceced_lines_table_usuario_success = 0
        self.__qtd_proceced_lines_table_municipio_success = 0
        self.__qtd_proceced_lines_table_place_success = 0
        self.__qtd_proceced_lines_table_pedido_success = 0
        self.__qtd_proceced_lines_table_pedido_errors = 0
        self.__qtd_proceced_lines_table_municipio_errors = 0
        self.__qtd_proceced_lines_table_place_errors = 0
        self.__qtd_proceced_lines_table_usuario_errors = 0
    def proccess(self):
    
        for aba_excel, name_table in self.__tables_mapping.items():
            print(f"Processando a aba: {aba_excel}...")
            
            #leio a aba do arquivo
            df = pd.read_excel(self.__excel_file, sheet_name=aba_excel)

            df.where(pd.notnull(df), None)


            #crio uma lista para salvar os nomes das colunas em snake_case
            #isso foi feito, pois, no arquivo, os nomes das colunas estao em camelCase, e para seguir a convenacao
            #sql, preferir criar o nome das colunas das tabelas no banco de dados no formato snake_case 
            cols_snake = []
            for c in df.columns:
                s1 = re.sub(r'([a-z])([A-Z])', r'\1_\2', c).lower() 
                cols_snake.append(s1)

            if 'CreatedAt' in df.columns:
                df['CreatedAt'] = pd.to_datetime(df['CreatedAt']).dt.strftime('%Y-%m-%d')
            
            
            # itero sobre as linhas  para salvar no banco de dados
            for _, row in df.iterrows():
                valores = row.tolist()

                if aba_excel == "Usuario":
                    user = User(valores[0], valores[1], valores[2], valores[3], self.__validate).validate_user()

                    try: 
                        self.__db.upsert(name_table, cols_snake, valores)
                        self.__qtd_proceced_lines_table_usuario_success += 1
                    except: 
                        self.__qtd_proceced_lines_table_usuario_errors += 1
                        print(f"tabela de pedido: erro na linha {self.__qtd_proceced_lines_table_usuario_errors + self.__qtd_proceced_lines_table_usuario_success}")
                        continue 

                if aba_excel == "Municipio":
                    municipio = Municipality(valores[0], valores[1], valores[2], self.__validate).validate()
                    
                    try: 
                        self.__db.upsert(name_table, cols_snake, valores)
                        self.__qtd_proceced_lines_table_municipio_success += 1
                    except: 
                        self.__qtd_proceced_lines_table_municipio_errors += 1
                        print(f"tabela de pedido: erro na linha {self.__qtd_proceced_lines_table_municipio_errors + self.__qtd_proceced_lines_table_municipio_success}")
                        continue

                if aba_excel == "Place":
                    place = Place(valores[0], valores[1], valores[2], valores[3], valores[4], self.__validate).validate()
                    
                    try: 
                        self.__db.upsert(name_table, cols_snake, valores)
                        self.__qtd_proceced_lines_table_place_success += 1
                    except: 
                        self.__qtd_proceced_lines_table_place_errors += 1
                        print(f"tabela de pedido: erro na linha {self.__qtd_proceced_lines_table_place_errors + self.__qtd_proceced_lines_table_place_success}")
                        continue
                    
                if aba_excel == "Pedido":
                    order = Order(valores[0], valores[1], valores[2], valores[3], valores[4], self.__validate).validate()

                    try: 
                        self.__db.upsert(name_table, cols_snake, valores)
                        self.__qtd_proceced_lines_table_pedido_success += 1
                    except: 
                        self.__qtd_proceced_lines_table_pedido_errors += 1
                        print(f"tabela de pedido: erro na linha {self.__qtd_proceced_lines_table_pedido_success + self.__qtd_proceced_lines_table_pedido_errors}")
                        continue

                        
                    

        print("---------------------------------------------------------------------------------------------")
        print("                                      RESUMO DA ETL                                          ")
        print("----------------------------------------------------------------------------------------------")
        print(f"  - Numero de linhas processadas com sucesso na tabela usuario: {self.__qtd_proceced_lines_table_usuario_success}")
        print(f"  - Numero de linhas processadas com sucesso na tabela municipio: {self.__qtd_proceced_lines_table_municipio_success}")
        print(f"  - Numero de linhas processadas com sucesso na tabela place: {self.__qtd_proceced_lines_table_place_success}")        
        print(f"  - Numero de linhas processadas com sucesso na tabela pedido: {self.__qtd_proceced_lines_table_pedido_success}")
        print()
        print(f"  - Numero de linhas processadas com erro na tabela usuario: {self.__qtd_proceced_lines_table_usuario_errors}")
        print(f"  - Numero de linhas processadas com erro na tabela municipio: {self.__qtd_proceced_lines_table_municipio_errors}")
        print(f"  - Numero de linhas processadas com erro na tabela place: {self.__qtd_proceced_lines_table_place_errors}")        
        print(f"  - Numero de linhas processadas com erro na tabela pedido: {self.__qtd_proceced_lines_table_pedido_errors}")
        print("----------------------------------------------------------------------------------------------")