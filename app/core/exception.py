class AppError(Exception):

    code = "app error"
    message="Application error"

    def __init__(self,message:str | None = None)->None:
        self.message= message or self.__class__.message
        super().__init__(self.message)

class TaskNotFoundError(AppError):
    code = "task not found"
    message = "task not found"


class DatabaseError(AppError):
    code= "database error"
    message="A database error occured"

    