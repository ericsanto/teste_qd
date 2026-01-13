from unidecode import unidecode


STATUS_USER_AND_PLACE = ("ATIVO", "INATIVO", "BLOQUEADO")
STATUS_ORDER = ("ENTREGUE", "NAO ENTREGUE")

class Validate:

    def __init__(self):
        pass

    def validate_status(self, status):
       
        if not isinstance(status, str):
            raise ValueError("The name field must be of type string.")


        if status == ""  or status == None:
            raise ValueError("The field status cannot be empty.")  

        if unidecode(status.upper().strip()) not in STATUS_USER_AND_PLACE:
            raise ValueError("The user's status should only be ATIVO, INATIVO, or BLOQUEADO.")

    def validate_name(self, name):
        if not isinstance(name, str):
            raise ValueError("The name field must be of type string.")

        if name.strip() == "" or  name ==  None or name == "":
            raise ValueError("The username cannot be empty.")

    def validate_created_At(self, created_At):
        if created_At == "" or created_At ==  None:
            raise ValueError("The created_at cannot be empty.")


    def validate_status_order(self, status):
        if status == ""  or status == None or status.split() == "":
            raise ValueError("The user's status cannot be empty.")  

        if unidecode(status.upper().strip()) not in STATUS_ORDER:
            raise ValueError("The order status should only be ATIVO, INATIVO, or BLOQUEADO.")

    def validate_id(self, id):
        if not isinstance(id, (int, float)):
            raise ValueError("The ID fields must be of type integer.")