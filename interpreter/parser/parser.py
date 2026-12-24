lazy from interpreter.lexer.tokenizer import Token
lazy from interpreter.lexer.tokenizer import TokenType
lazy from interpreter.parser.node.object import Object
lazy from interpreter.parser.node.attributes import int_attributes
lazy from interpreter.parser.node.attributes import decimal_attributes

class Expectations:
    def __init__(self, lst: list):
        self.list = lst

    def expect_token(self, index: int, *tokentype, error: bool=True, mainSource: int | None = None):
        tok = self.list[index]
        source = self.list[mainSource]

        if isinstance(tok, Token) and tok.type in tokentype or any(isinstance(tok, t) for t in tokentype if isinstance(t, type)):
            return
        else:
            raise Exception(f"Expected token(s) '{tokentype if len(tokentype) != 1 else tokentype[0]}' {"" if mainSource is None else (("before " if mainSource > index else "after ") + (f"token '{source}'"))}, got '{tok.type if isinstance(tok, Token) else tok.tok.type}'")

class Parser:
    def to_objects(lst: list[Token]):
        lst = lst.copy()

        for idx, tok in enumerate(lst):
            match tok.type:
                case TokenType.INT: lst[idx] = Object(tok, int_attributes)
                case TokenType.DECIMAL: lst[idx] = Object(tok, decimal_attributes)
        return lst

    def evaluate_syntax(lst):
        expecter = Expectations(lst)
        for idx, item in enumerate(lst):
            if isinstance(item, Token):
                if item.isoperatortoken():
                    left = lst[idx - 1]
                    right = lst[idx + 1]
                    expecter.expect_token(idx - 1, TokenType.IDENTIFIER, Object, mainSource=idx)
                elif item.type == TokenType.EQ:
                    expecter.expect_token(idx - 1, TokenType.IDENTIFIER, mainSource=idx)
                elif item.type == TokenType.DEL: expecter.expect_token(idx + 1, TokenType.IDENTIFIER, mainSource=idx)

        return lst

    def parse(lst):
        lst = lst.copy()

        lst = Parser.to_objects(lst)
        lst = Parser.evaluate_syntax(lst)

        return lst