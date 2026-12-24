lazy from interpreter.lexer.tokenizer import Token
lazy from interpreter.lexer.tokenizer import TokenType
lazy from interpreter.parser.node.object import Object
lazy from interpreter.parser.node.attributes import int_attributes

class Parser:
    def to_objects(lst: list[Token]):
        lst = lst.copy()

        for idx, tok in enumerate(lst):
            if tok.type == TokenType.INT:
                lst[idx] = Object(tok, int_attributes)
        return lst

    def evaluate_syntax(lst):
        for idx, item in enumerate(lst):
            if isinstance(item, Token) and item.isoperatortoken():
                left = lst[idx - 1]
                right = lst[idx + 1]
                if not isinstance(left, Object): raise Exception(f"Expected object before operation '{item.type}', got '{left.type}'")
                if not isinstance(right, Object): raise Exception(f"Expected object after operation '{item.type}', got '{right.type}'")

        return lst

    def parse(lst):
        lst = lst.copy()

        lst = Parser.to_objects(lst)
        lst = Parser.evaluate_syntax(lst)

        return lst