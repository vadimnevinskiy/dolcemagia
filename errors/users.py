class UserUndefined(Exception):
    def __init__(
        self,
        user_id: int | None = None,
        email: str | None = None,
    ):
        self.user_id = user_id
        self.email = email

        identifier = f"id={user_id}" if user_id is not None else f"email={email}"
        super().__init__(f"User undefined {identifier}")


class UserAlreadyExists(Exception):
    def __init__(self, email: str):
        self.email = email
        super().__init__(f"Email {email} already exists")
