import importlib
import sys

import uvicorn

sys.path.insert(0, r'C:\Users\almba\OneDrive\Desktop\FLUXAI_V2')
m = importlib.import_module('backend.app.main')
print('=== SERVING APP FROM:', m.__file__)
print('=== ROUTES AT STARTUP:', [r.path for r in m.app.router.routes])
uvicorn.run(m.app, host='127.0.0.1', port=8023, log_level='info')
