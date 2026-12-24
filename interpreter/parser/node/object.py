from interpreter.parser.node.attributes import attributes as attrs

class Object:
    def __init__(self, tok, attributes: dict | None = None):
        if attributes is None: attributes = {}

        self.attributes = attrs | attributes

        self.tok = tok