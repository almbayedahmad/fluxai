import sys

print("sys.executable =", sys.executable)
print("sys.path[0]   =", sys.path[0])
try:
    import backend

    print("backend.__file__ =", getattr(backend, "__file__", None))
    try:
        import backend.app.main as m

        print("backend.app.main.__file__ =", m.__file__)
        print("routes_at_import =", [r.path for r in m.app.router.routes])
        print("app_title, app_version =", m.app.title, m.app.version)
    except Exception as e:
        print("FAILED import backend.app.main:", repr(e))
except Exception as e:
    print("FAILED import backend:", repr(e))
