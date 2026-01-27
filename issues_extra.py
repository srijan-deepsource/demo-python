import os
import sys
import subprocess

# Extra issues collected here for PR review testing

SECRET = "supersecretkey123"  # hardcoded secret


def infinite_loop():
    while True:
        pass  # infinite loop


def recursion_issue(n):
    return n * recursion_issue(n-1)  # missing base case


def use_eval(expr):
    return eval(expr)  # eval usage


def open_without_context():
    f = open('file.txt', 'w')
    f.write('data')
    return f  # file handle returned, never closed


def call_subprocess():
    subprocess.call('rm -rf /', shell=True)  # dangerous


def incorrect_exception_handling():
    try:
        int('a')
    except Exception:
        return 1


def shadowing():
    list = [1,2,3]
    dict = {'a':1}
    return list, dict


def type_error():
    return 'a' + 1  # type error


def out_of_bounds():
    arr = [0]
    return arr[1]  # index error
