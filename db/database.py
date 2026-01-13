import mysql.connector


class Database:

    def __init__(self, host, user, password, database):
        self.__config = {
            "host": host, 
            "user": user, 
            "password": password,
        }

        if database:
            self.__config["database"] = database

        self.conn = None

    def connect(self):
        self.conn = mysql.connector.connect(**self.__config)

    
    def close(self):
        if self.conn and self.conn.is_connected():
            self.conn.close()

    def get_cursor(self, dictionary=False):
        return self.conn.cursor(dictionary=dictionary)
        

    def run_sql_file(self, path):
        with open(path, "r", encoding="utf-8") as f:

            sql_content = f.read()
            
        commands = sql_content.split(';')

        cursor = self.get_cursor()
        
        for command in commands:
            command = command.strip()
            if command: 
                try:
                    cursor.execute(command)
                except mysql.connector.Error as err:
                    print(f"Erro no comando: {command[:50]}... \nErro: {err}")
                    raise                     
        self.conn.commit()
        cursor.close()
        

        self.conn.database = "teste_qd"



    def upsert(self, table_name, columns_name:[str], values:[]):

        str_columns = ", ".join(columns_name)

        placeholders = ", ".join(["%s"] * len(values))

        update_str = ""

        for i, c in enumerate(columns_name[1:]):
          
            update_parts = f"{c} = VALUES({c})"
            
            if i < len(columns_name[1:]) - 1:
                update_str += update_parts + ", "
            else:
                update_str += update_parts

        query = f"INSERT INTO {table_name}({str_columns}) VALUES({placeholders}) ON DUPLICATE KEY UPDATE {update_str}"

        cursor = self.get_cursor()
        cursor.execute(query, values)
        self.conn.commit()
        