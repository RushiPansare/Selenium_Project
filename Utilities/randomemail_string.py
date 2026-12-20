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

def random_password():
    chars = (
        random.choice(string.ascii_uppercase) +
        random.choice(string.ascii_lowercase) +
        random.choice(string.digits) +
        random.choice("!@#$%") +
        ''.join(random.choices(string.ascii_letters + string.digits + "!@#$%", k=5))
    )
    return ''.join(random.sample(chars, len(chars)))

def random_name():
    return ''.join(random.choices(string.ascii_lowercase, k=5))

def random_new_password():
    chars = (
        random.choice(string.ascii_uppercase) +
        random.choice(string.ascii_lowercase) +
        random.choice(string.digits) +
        random.choice("!@#$%") +
        ''.join(random.choices(string.ascii_letters + string.digits + "!@#$%", k=5))
    )
    return ''.join(random.sample(chars, len(chars)))

#Below  method for only dropdown 
def random_number():
    num=random.randint(0,4)
    return num