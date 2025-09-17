import importlib
import sys

sys.path.insert(0, r'C:\Users\almba\OneDrive\Desktop\FLUXAI_V2')
sys.path.insert(0, r'C:/Users/almba/OneDrive/Desktop/FLUXAI_V2/backend')
m = importlib.import_module('app.main')
routes = sorted([r.path for r in m.app.router.routes])
print('ROUTES:', routes)
