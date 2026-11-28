from model import run,reviewer

def test_known():
    assert run("returns")["status"]=="approved"

def test_unknown():
    assert run("unknown")["status"]=="review"

def test_unsupported():
    assert not reviewer("invented",[{"text":"known"}])
