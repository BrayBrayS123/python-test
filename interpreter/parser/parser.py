lazy from interpreter.lexer.tokenizer import Token
lazy from interpreter.lexer.tokenizer import TokenType
lazy from interpreter.parser.node.object import Object
lazy from interpreter.parser.node.attributes import int_attributes
lazy from interpreter.parser.node.attributes import decimal_attributes
lazy from interpreter.parser.node.attributes import text_attributes

def comma_split(lst: list):
    new_lst = []
    cr_lst = []
    for item in lst:
        if isinstance(item, Token) and item.type == TokenType.COMMA:
            new_lst.append(cr_lst.copy())

            cr_lst = []
        else:
            cr_lst.append(item)

    new_lst.append(cr_lst.copy())

    return new_lst

class Expectations:
    def __init__(self, lst: list):
        self.list = lst

    def expect_token(self, index: int, *tokentype, error: bool=True, mainSource: int | None = None):
        tok = self.list[index]
        source = self.list[mainSource] if mainSource is not None else None

        if isinstance(tok, Token) and tok.type in tokentype or any(isinstance(tok, t) for t in tokentype if isinstance(t, type)):
            return
        elif error:
            raise Exception(f"Expected token(s) '{tokentype if len(tokentype) != 1 else tokentype[0]}' {"" if mainSource is None else (("before " if mainSource > index else "after ") + (f"token '{source}'"))}, got '{tok.type if isinstance(tok, Token) else tok.tok.type}'")

class Parser:
    def parse_parenthesis_nodes(lst: list[Token]):
        lst = lst.copy()

        idx = 0
        tok = None

        while idx < len(lst):
            tok = lst[idx]

            if tok.type == TokenType.LPAR:
                lefts = 1
                rights = 0

                start: int = idx

                idx += 1


                while idx < len(lst):
                    tok = lst[idx]

                    if tok.type == TokenType.LPAR:
                        lefts += 1
                    elif tok.type == TokenType.RPAR:
                        rights += 1

                    if lefts == rights:
                        break
                    idx += 1
                else:
                    raise Exception("Parenthesis has not been closed.")

                end = idx

                lst[start:end + 1] = [Token(TokenType.PARENTHESIS, lst[start + 1:end])]

                idx = -1
            elif tok.type == TokenType.RPAR:
                raise Exception(f"Unexpected token: ')'")
            elif tok.type == TokenType.PARENTHESIS:
                tok.val = Parser.parse_parenthesis_nodes(tok.val)
            idx += 1

        return lst

    def parse_function_nodes(lst: list[Token | Object]):
        lst = lst.copy()
        idx = 0
        tok = None

        expecter = Expectations(lst)

        while idx < len(lst):
            tok = lst[idx]

            if isinstance(tok, Object) or tok.type == TokenType.IDENTIFIER:
                try:
                    expectation = expecter.expect_token(idx + 1, TokenType.PARENTHESIS)
                except Exception as e:
                    pass
                else:
                    lst[idx:idx + 2] = [Token(TokenType.CALL, {"caller": lst[idx], "arguments": comma_split(lst[idx + 1].val)})]
                    idx = -1
            idx += 1

        return lst

                
                    
    def to_objects(lst: list[Token]):
        lst = lst.copy()

        for idx, tok in enumerate(lst):
            match tok.type:
                case TokenType.INT: lst[idx] = Object(tok, int_attributes)
                case TokenType.DECIMAL: lst[idx] = Object(tok, decimal_attributes)
                case TokenType.TEXT: lst[idx] = Object(tok, text_attributes)
                case TokenType.PARENTHESIS: tok.val = Parser.to_objects(tok.val)
        return lst

    def evaluate_syntax(lst):
        expecter = Expectations(lst)
        for idx, item in enumerate(lst):
            if isinstance(item, Token):
                if item.isoperatortoken():
                    left = lst[idx - 1]
                    right = lst[idx + 1]

                    expecter.expect_token(idx - 1, TokenType.IDENTIFIER, TokenType.PARENTHESIS, Object, mainSource=idx)
                    expecter.expect_token(idx + 1, TokenType.IDENTIFIER, TokenType.PARENTHESIS, Object, mainSource=idx)
                if item.type == TokenType.PARENTHESIS:
                    item.val = Parser.evaluate_syntax(item.val)
                elif item.type == TokenType.EQ:
                    expecter.expect_token(idx - 1, TokenType.IDENTIFIER, mainSource=idx)
                elif item.type == TokenType.DEL: expecter.expect_token(idx + 1, TokenType.IDENTIFIER, mainSource=idx)

        return lst

    def parse(lst):
        lst = lst.copy()

        lst = Parser.parse_parenthesis_nodes(lst)
        lst = Parser.to_objects(lst)
        lst = Parser.parse_function_nodes(lst)
        lst = Parser.evaluate_syntax(lst)

        return lst