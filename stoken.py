from itsdangerous import URLSafeTimedSerializer
salt="verify"
def entoken(data):
    serializer=URLSafeTimedSerializer("chandu")
    return serializer.dumps(data,salt=salt)
def dntoken(data):
    serializer=URLSafeTimedSerializer("chandu")
    return serializer.loads(data,salt=salt)