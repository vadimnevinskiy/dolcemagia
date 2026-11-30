class UserUndefined(Exception):
    def __init__(self, user_id: int):
        self.user_id = user_id
        super().__init__(f"User undefined {user_id}")


class UserAlreadyExists(Exception):
    def __init__(self, email: str):
        self.email = email
        super().__init__(f"Email {email} already exists")
