from validate.validate import Validate

class User:
    def __init__(self, id,name, created_at, status, validate:Validate):
        self.__id = id
        self.__name = name
        self.__created_at = created_at
        self.__status = status.upper()
        self.__validate = validate

    def validate_user(self):

        self.__validate.validate_name(self.__name)
        self.__validate.validate_status(self.__status)
        self.__validate.validate_id(self.__id)

        

    def get_name(self):
        return self.__name

    def get_status(self):
        return self.__status

    def get_id(self):
        return self.__id

    def get_created_At(self):
        return self.__created_at