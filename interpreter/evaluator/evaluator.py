lazy from dataclasses import dataclass
lazy from interpreter.lexer.tokenizer import PLUS, MINUS, MUL, DIV, EQ, DEL, NONE
lazy from interpreter.lexer.tokenizer import Token
lazy from interpreter.lexer.tokenizer import TokenType
lazy from interpreter.parser.node.object import Object
lazy from interpreter.environment.environment import Environment, MISSING

lazy from contextlib import suppress

@dataclass
class Evaluator:
    environment: Environment | None = None
    def find(self, tok, lst) -> int:
        try: return lst.index(tok)
        except ValueError: return float('inf')
    def find_by_tok_type(self, type, lst) -> int:
        for idx, tok in enumerate(lst):
            if isinstance(tok, Token) and tok.type == type:
                return idx

        return float('inf')
    def highest_precedence(self, lst: list) -> int:
        delete = self.find(DEL, lst)

        eq = self.find(EQ, lst)
        ident = self.find_by_tok_type(TokenType.IDENTIFIER, lst)
        par = self.find_by_tok_type(TokenType.PARENTHESIS, lst)
        call = self.find_by_tok_type(TokenType.CALL, lst)
        add = self.find(PLUS, lst)
        sub = self.find(MINUS, lst)
        mul = self.find(MUL, lst)
        div = self.find(DIV, lst)

        if delete != float('inf'): return delete

        if eq != float('inf'): return eq
        if ident != float('inf'): return ident
        if call != float('inf'): return call
        if par != float('inf'): return par
        if mul < div: return mul
        if div < mul: return div
        if add < sub: return add
        if sub < add: return sub
        return None
    def evaluate(self, lst: list, return_obj=False):
        lst = lst.copy()

        if isinstance(lst[-1], Token) and lst[-1].type == TokenType.EOL: lst.pop()

        if not lst: return None if not return_obj else Object(NONE, {})

        while (len(lst) > 1 or (lst[0].important if isinstance(lst[0], Token) else lst[0].tok.important)):
            index = self.highest_precedence(lst)
            tok = lst[index]

            with suppress(IndexError):
                left = lst[index - 1]
                right = lst[index + 1]

            calculation = None

            match tok.type:
                case TokenType.PLUS: calculation = left.attributes["__add__"](left, right)
                case TokenType.MINUS: calculation = left.attributes["__sub__"](left, right)
                case TokenType.MUL: calculation = left.attributes["__mul__"](left, right)
                #case TokenType.DIV: calculation = left.attributes["__div__"](left, right)
                case TokenType.PARENTHESIS:
                    calculation = self.evaluate(tok.val, True)
                    lst[index] = calculation

                    continue
                case TokenType.CALL:
                    caller = tok.val["caller"]
                    args = tok.val["arguments"]

                    match caller.val:
                        case "log":
                            strings = []
                            for arg in args:
                                strings.append(str(self.evaluate(arg)))

                            print(" ".join(strings))

                            return " ".join(strings)
                case TokenType.EQ:
                    identifier = left
                    expression = lst[index + 1:]
                    calculation = self.evaluate(expression, True)

                    self.environment.add(left.val, calculation)

                    return calculation.tok.val if not return_obj else calculation
                case TokenType.IDENTIFIER:
                    value = self.environment.get(tok.val)
                    if value is None: raise Exception(f"'{tok.val}' is not defined.")

                    calculation = value["object"]

                    lst[index] = calculation

                    continue
                case TokenType.DEL:
                    identifier = right

                    value = self.environment.remove(identifier.val)

                    if value == MISSING:
                        raise Exception(f"'{tok.val}' is not defined.")

                    return

            lst[index] = calculation
            
            lst[index - 1] = None
            lst[index + 1] = None

            lst = [thing for thing in lst if thing is not None]

        return lst[0].tok.val if not return_obj else lst[0]


