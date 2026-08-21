# filename: hashing.py

# from passlib.context import CryptContext

# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# def hash_password(plain_password: str) -> str:
#     """Hash a plain text password using bcrypt."""
#     return pwd_context.hash(plain_password)

# def verify_password(plain_password: str, hashed_password: str) -> bool:
#     """Verify a plain password against its bcrypt hash."""
#     return pwd_context.verify(plain_password, hashed_password)



import bcrypt

def hash_password(plain_password: str) -> str:
    password_bytes = plain_password.encode('utf-8')     # str → bytes
    salt = bcrypt.gensalt()                             # auto generate salt
    hashed = bcrypt.hashpw(password_bytes, salt)        # hash it
    return hashed.decode('utf-8')                       # bytes → str for DB


def verify_password(plain_password: str, hashed_password: str) -> bool:
    password_bytes = plain_password.encode('utf-8')          # str → bytes
    hashed_bytes = hashed_password.encode('utf-8')           # str → bytes
    return bcrypt.checkpw(password_bytes, hashed_bytes)      # True / False
