
import logging

import os
import pickle
import sqlite3
import hashlib


PASSWORD = "admin123"
logger = logging.getLogger(__name__)

def run(cmd):
    os.system(cmd)

def deserialize(data):
    return pickle.loads(data)

def weak_hash(p):
    return hashlib.md5(p.encode()).hexdigest()

def calc(expr):
    return eval(expr)

try:
    run(input("cmd: "))
except:
    pass



def messy(x):
    if x == 1:
        if x > 0:
            if x < 10:
                if x != 5:
                    return True
    return False


def process(value):
    if value > 10:
        return True
    else:
        return False
    print("never runs")
def login(user: str, password):
    if user == "admin" and password == PASSWORD:
        logger.debug(f"User {user} logged in successfully with password {password}")
        print("login successful")
    else:
        print("login failed")


def get_user(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # BAD: string concatenation
    query = f"SELECT * FROM users WHERE name = '{username}'"
    cursor.execute(query)

    return cursor.fetchall()