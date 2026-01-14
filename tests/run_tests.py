import sys
from pathlib import Path
# ensure project root is on sys.path when run from tests/
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app.app import app

print('Running basic tests...')
client = None
# Use test_client if available
if hasattr(app, 'test_client'):
    client = app.test_client()
elif callable(getattr(app, 'test_client', None)):
    client = app.test_client()
else:
    # fallback: if app provides test_client via attribute
    client = app.test_client()

# index
r = client.get('/')
assert r.status_code == 200, f"index status != 200: {r.status_code}"
if hasattr(r, 'data') and r.data:
    print('index content length:', len(r.data))
else:
    print('index returned no data')

# health
r2 = client.get('/health')
assert r2.status_code == 200, f"health status != 200: {r2.status_code}"
assert getattr(r2, 'json', None) == {'status': 'ok'}, f"health json != expected: {getattr(r2,'json',None)}"

print('All (basic) tests passed!')
