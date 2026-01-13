from validate.validate import Validate


class Place:
    def __init__(self, place_id:int, name:str, municipality_id:int, created_At:str, status:str, validate: Validate):
        self.__place_id = place_id
        self.__name = name
        self.__municipality_id = municipality_id
        self.__created_At = created_At
        self.__status = status.upper()
        self.__validate = validate


    def validate(self):
        self.__validate.validate_status(self.__status)
        self.__validate.validate_name(self.__name)
        self.__validate.validate_created_At(self.__created_At)
        self.__validate.validate_id(self.__place_id)
        self.__validate.validate_id(self.__municipality_id)

    
    def get_name(self):
        return self.__name

    def get_status(self):
        return self.__status

    def get_id(self):
        return self.__place_id

    def get_created_At(self):
        return self.__created_at

    def get_municipality_id(self):
        return self.__municipality_id