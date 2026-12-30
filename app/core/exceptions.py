class TodoNotFound(Exception):
    def __init__(self, todo_id: int):
        self.todo_id = todo_id

class UsernameTaken(Exception):
    pass

class InvalidCredentials(Exception):
    pass

class InvalidToken(Exception):
    pass