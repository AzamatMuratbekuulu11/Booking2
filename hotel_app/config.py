# import secrets
# print(secrets.token_hex(32))

import os
from dotenv import load_dotenv


load_dotenv()
SECRET_KEYS = os.getenv('SECRET_KEYS')
ALGORITHM = 'HS256'
ACCESS_TOKEN_LIFETIME = 30
REFRESH_TOKEN_LIFETIME = 3