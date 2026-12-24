MISSING = sentinel("MISSING")

class Environment:
    def __init__(self):
        self.objects = {}

    def add(self, name, obj, static=False):
        self.objects[name] = {"object": obj, "static": static}

    def remove(self, name):
        if name not in self.objects: return MISSING

        del self.objects[name]

    def get(self, name):
        return self.objects.get(name, None)