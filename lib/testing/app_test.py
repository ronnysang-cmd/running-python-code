import os
from os import path
import subprocess

def test_app_py_exists():
    """lib/app.py exists in lib directory"""
    assert(path.exists("lib/app.py"))

def test_app_py_is_executable():
    """lib/app.py is executable"""
    assert(os.access("lib/app.py", os.R_OK))

def test_app_py_prints_hello_world():
    """lib/app.py prints "Hello World! Pass this test, please." """
    result = subprocess.run(["python", "lib/app.py"], capture_output=True, text=True)
    assert "Hello World! Pass this test, please." in result.stdout