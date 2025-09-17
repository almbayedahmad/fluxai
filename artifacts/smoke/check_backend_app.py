import importlib
import sys

sys.path.insert(0, r"C:\Users\almba\OneDrive\Desktop\FLUXAI_V2")
m = importlib.import_module("backend.app.main")
print("MAIN_FILE:", m.__file__)
print("ROUTES:", sorted([r.path for r in m.app.router.routes]))
