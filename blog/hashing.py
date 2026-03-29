from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class Hash():
    def bcrypt(self, password: str) -> str:
        hashed_password = pwd_context.hash(password)
        return hashed_password


    def verify(plain_password: str, hashed_password: str):
        return pwd_context.verify(plain_password, hashed_password)