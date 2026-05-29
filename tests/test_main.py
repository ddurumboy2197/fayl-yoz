# test_fayl.py
import pytest
from fayl import Fayl

def test_fayl_yozish():
    fayl = Fayl()
    fayl.yozish("Test matni")
    assert fayl.ochirish() == "Test matni"

def test_fayl_yozish_bos():
    fayl = Fayl()
    fayl.yozish("")
    assert fayl.ochirish() == ""

def test_fayl_yozish_kenglik():
    fayl = Fayl()
    fayl.yozish("a" * 1000)
    assert fayl.ochirish() == "a" * 1000

def test_fayl_yozish_kenglik_1():
    fayl = Fayl()
    fayl.yozish("a" * 1001)
    assert fayl.ochirish() == "a" * 1001
