class Container:
    def __init__(s): s.registry={}; s.singletons={}
    def register(s, name, factory, singleton=False):
        s.registry[name] = {"factory": factory, "singleton": singleton}
    def resolve(s, name):
        entry = s.registry.get(name)
        if not entry: raise KeyError(f"Not registered: {name}")
        if entry["singleton"]:
            if name not in s.singletons: s.singletons[name] = entry["factory"](s)
            return s.singletons[name]
        return entry["factory"](s)
    def __getitem__(s, name): return s.resolve(name)
def demo():
    c = Container()
    c.register("config", lambda _: {"db": "postgres", "port": 5432}, singleton=True)
    c.register("db", lambda c: f"Connection({c['config']['db']}:{c['config']['port']})", singleton=True)
    c.register("repo", lambda c: f"Repo(db={c['db']})")
    print(f"Config: {c['config']}")
    print(f"DB: {c['db']}")
    print(f"Repo1: {c['repo']}"); print(f"Repo2: {c['repo']}")
    print(f"DB same instance: {c['db'] is c['db']}")
    print(f"Repo same instance: {c['repo'] is c['repo']}")
if __name__ == "__main__": demo()
