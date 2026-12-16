import random 
import string 

# def random_email_genrator(size=5,chars=string.ascii_letters+string.digits):
#     for x in range(size):
#         return ''.join(random.choice(chars))

import random
import string

def random_email_genrator():
    username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return username + "@gmail.com"

    