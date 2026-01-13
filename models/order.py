from validate.validate import Validate
from unidecode import unidecode

class Order:
    def __init__(self, order_id:int, place_id:int, user_id:int, created_At:str, status:str, validate:Validate):
        self.__order_id = order_id
        self.__place_id = place_id
        self.__user_id = user_id
        self.__created_At = created_At
        self.__status = unidecode(status.upper())
        self.__validate = validate
    
    def validate(self):
        self.__validate.validate_status_order(self.__status)
        self.__validate.validate_id(self.__place_id)
        self.__validate.validate_id(self.__user_id)
        self.__validate.validate_id(self.__order_id)