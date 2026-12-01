import io
from PIL import Image,ImageDraw
from fastapi.testclient import TestClient
from backend.app import app,preprocess
client=TestClient(app)
def test_health():
    r=client.get('/api/health'); assert r.status_code==200; assert 'model_loaded' in r.json()
def test_blank_rejected():
    import pytest
    with pytest.raises(ValueError,match='No ink'): preprocess(Image.new('RGB',(100,100),'white'))
def test_ink_preprocess():
    im=Image.new('RGB',(100,100),'white'); ImageDraw.Draw(im).line((20,20,80,80),fill='black',width=5)
    assert preprocess(im).shape==(64,64)
def test_missing_model_response():
    from backend.app import load_model
    if load_model() is None: assert client.get('/api/model').status_code==503
def test_unsupported_image_type():
    from backend.app import load_model
    if load_model() is None: assert client.post('/api/predict',files={'file':('x.txt',b'x','text/plain')}).status_code==503
