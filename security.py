import hashlib


def hash_password(password):
    hashed = hashlib.sha256(password.encode()).hexdigest()
    return hashed


# is password is correct
def verify_password(typed_password, stored_hash):
    new_hash = hash_password(typed_password)


    if new_hash == stored_hash:
        return True
    else:
        return False
    
#this code was inspired by https://www.geeksforgeeks.org/python/how-to-hash-passwords-in-python/ 