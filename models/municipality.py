from validate.validate import Validate

class Municipality:
    def __init__(self, municipality_id:int, name:str, created_At:str, validate:Validate):
        self.__municipality_id = municipality_id
        self.__name = name
        self.__created_At = created_At
        self.__validate = validate

    def validate(self):
        self.__validate.validate_name(self.__name)
