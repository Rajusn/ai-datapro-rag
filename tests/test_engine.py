from engine import extract,chunks
import pytest

def test_text(): assert extract('a.txt',b'hello')=='hello'
def test_json(): assert 'hello' in extract('a.json',b'{"x":"hello"}')
def test_chunks():
    c=chunks('a','abcdefghij',size=5,overlap=1)
    assert c[0]['text']=='abcde' and c[1]['text']=='efghi'
    assert c[0]['source']=='a'
def test_unsupported():
    with pytest.raises(ValueError): extract('a.exe',b'abc')
def test_overlap():
    with pytest.raises(ValueError): chunks('a','abc',size=3,overlap=3)
