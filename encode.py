import datetime

import jwt
from config import ALGORITHM,SECRET_KEY

Payload={
    "name":"foysal",
    "id":1,
    "email":"foysal@gmail.com",
    "iss":"foysal.com",
    "iat":datetime.datetime.now(datetime.timezone.utc),
    "exp":datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=24)
}

token=jwt.encode(Payload,SECRET_KEY,algorithm=ALGORITHM)

print(token)