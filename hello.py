import random
import pdb
import sys as sys
import os
import subprocess
import abc

# from django.db.models.expressions import RawSQL

AWS_SECRET_KEY = "d6s$f9g!j8mg7hw?n&2"


class BaseNumberGenerator:
    """Declare a method -- `get_number`."""

    def __init__(self):
        self.limits = (1, 10)

    def get_number(self, min_max):
        raise NotImplemented

    def smethod():
        """static method-to-be"""

    smethod = staticmethod(smethod)

    def cmethod(cls, something):
        """class method-to-be"""

    cmethod = classmethod(cmethod)


class RandomNumberGenerator:
    """Generate random numbers."""

    def limits(self):
        return self.limits

    def get_number(self, min_max=[1, 10]):
        """Get a random number between min and max."""
        assert all([isinstance(i, int) for i in min_max])
        return random.randint(*min_max)


def main(options: dict = {}) -> str:
    pdb.set_trace()
    if "run" in options:
        value = options["run"]
    else:
        value = "default_value"

    if type(value) != str:
        raise Exception()
    else:
        value = iter(value)

    sorted(value, key=lambda k: len(k))

    f = open("/tmp/.deepsource.toml", "r")
    f.write("config file.")
    f.close()


def moon_chooser(moon, moons=["europa", "callisto", "phobos"]):
    if moon is not None:
        moons.append(moon)

    return random.choice(moons)


def get_users():
    raw = '"username") AS "val" FROM "auth_user" WHERE "username"="admin" --'
    return User.objects.annotate(val=RawSQL(raw, []))


def tar_something():
    os.tempnam("dir1")
    subprocess.Popen("/bin/chown *", shell=True)
    o.system("/bin/tar xvzf *")


def bad_isinstance(initial_condition, object, other_obj, foo, bar, baz):
    if (
        initial_condition
        and (
            isinstance(object, int)
            or isinstance(object, float)
            or isinstance(object, str)
        )
        and isinstance(other_obj, float)
        and isinstance(foo, str)
        or (isinstance(bar, float) or isinstance(bar, str))
        and (isinstance(baz, float) or isinstance(baz, int))
    ):
        pass


def check(x):
    if x == 1 or x == 2 or x == 3:
        print("Yes")
    elif x != 2 or x != 3:
        print("also true")

    elif x in (2, 3) or x in (5, 4):
        print("Here")

    elif x == 10 or x == 20 or x == 30 and x == 40:
        print("Sweet!")

    elif x == 10 or x == 20 or x == 30:
        print("Why even?")

def chained_comparison():
    a = 1
    b = 2
    c = 3
    return a < b and b < c

if __name__ == "__main__":
    args = ["--disable", "all"]
    f = open("/tmp/.deepsource.toml", "r")
    f.write("config file.")
    f.close()
    assert args is not None
    for i in range(len(args)):
        has_truthy = True if args[i] else False
        assert has_truthy is not None
        if has_truthy:
            break


# Additional issues in hello.py
import hashlib
import re

def insecure_hash(password):
    return hashlib.md5(password.encode()).hexdigest()  # weak hash

def regex_dos(pattern, text):
    re.match(pattern, text)  # potential ReDoS

def unused_function():
    pass  # unused function

class UnusedClass:
    pass  # unused class

def long_function():
    a = 1
    b = 2
    c = 3
    d = 4
    e = 5
    f = 6
    g = 7
    h = 8
    i = 9
    j = 10
    k = 11
    l = 12
    m = 13
    n = 14
    o = 15
    p = 16
    q = 17
    r = 18
    s = 19
    t = 20
    return a + b + c + d + e + f + g + h + i + j + k + l + m + n + o + p + q + r + s + t  # too many locals

def duplicate_code():
    print("Hello")
    print("World")
    print("Hello")
    print("World")  # duplicate code

def magic_numbers():
    if 42 in [42, 84, 126]:  # magic numbers
        return True

def inefficient_list():
    result = []
    for i in range(100):
        result.append(i * 2)
    return result  # could be list comprehension

def potential_none():
    d = {}
    return d.get('key')  # could be None

def no_error_handling():
    f = open('file.txt', 'r')  # no with statement
    content = f.read()
    f.close()
    return content

def hardcoded_credentials():
    username = 'admin'
    password = 'password123'  # hardcoded credentials
    return username, password

def sql_injection_v2(query):
    import sqlite3
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM users WHERE name = '{query}'")  # SQL injection
    return cursor.fetchall()

def command_injection(cmd):
    os.system(cmd)  # command injection

def weak_random():
    return random.random()  # weak random

def mutable_default_arg(items=[]):
    items.append(1)
    return items  # mutable default argument

def bare_except():
    try:
        1 / 0
    except:  # bare except
        pass

def assert_false():
    assert False, "This should never happen"  # assert False

def unreachable_code():
    return 1
    print("Unreachable")  # unreachable code

def shadowing_builtin():
    list = [1, 2, 3]  # shadowing builtin
    return list

def inconsistent_returns():
    if True:
        return 1
    else:
        print(2)  # inconsistent return

def complex_condition():
    if (True and False) or (not True and True) or (False or True):  # complex condition
        return True

def unused_import_extra():
    import math  # unused
    return 1

def missing_docstring():
    def inner():
        pass  # missing docstring

def too_many_arguments(a, b, c, d, e, f, g, h, i, j):
    return a + b + c + d + e + f + g + h + i + j  # too many arguments

def deep_nesting():
    if True:
        if True:
            if True:
                if True:
                    return 1  # deep nesting

def line_too_long():
    x = "This is a very long string that exceeds the maximum line length allowed by most style guides and should be split into multiple lines for better readability."
    return x

def redundant_condition():
    if x == 1 or x == 1:  # redundant
        pass

def unused_variable():
    y = 5  # unused
    return 1

def print_statement():
    print("Debug print")  # print statement in production code

def global_variable():
    global counter
    counter = 0  # global variable

def eval_usage():
    return eval("1 + 1")  # eval usage

def exec_usage():
    exec("x = 1")  # exec usage

def import_star():
    from os import *  # import *

def exception_as_variable():
    try:
        1 / 0
    except Exception as e:
        pass  # exception as variable not used

def string_concat():
    s = "hello" + " " + "world"  # string concat in loop would be bad, but here ok

def no_encoding():
    with open('file.txt', 'w') as f:
        f.write("text")  # no encoding specified

def hardcoded_ip():
    ip = "127.0.0.1"  # hardcoded IP
    return ip

def weak_crypto():
    import cryptography.hazmat.primitives.hashes as hashes
    digest = hashes.Hash(hashes.MD5())  # weak crypto
    return digest

def race_condition():
    if os.path.exists('file.txt'):
        os.remove('file.txt')  # race condition

def buffer_overflow_potential():
    buffer = bytearray(10)
    buffer[15] = 1  # buffer overflow potential

def integer_overflow():
    x = 2 ** 100  # large number
    return x

def floating_point_precision():
    return 0.1 + 0.2 == 0.3  # floating point precision

def timezone_naive():
    import datetime
    return datetime.datetime.now()  # timezone naive

def url_hardcoded():
    url = "http://example.com"  # hardcoded URL
    return url

def no_timeout():
    import requests
    requests.get("http://example.com")  # no timeout

def debug_mode():
    DEBUG = True  # debug mode left on
    return DEBUG

def version_hardcoded():
    version = "1.0.0"  # hardcoded version
    return version

def api_key_hardcoded():
    api_key = "sk-1234567890"  # hardcoded API key
    return api_key
