lazy from dataclasses import dataclass
lazy from interpreter.lexer.tokenizer import PLUS, MINUS, MUL, DIV
lazy from interpreter.lexer.tokenizer import TokenType

@dataclass
class Evaluator:
    env: None = None
    def find(self, tok, lst) -> int:
        try: return lst.index(tok)
        except ValueError: return float('inf')
    def highest_precedence(self, lst: list) -> int:
        add = self.find(PLUS, lst)
        sub = self.find(MINUS, lst)
        mul = self.find(MUL, lst)
        div = self.find(DIV, lst)

        if mul < div: return mul
        if div < mul: return div
        if add < sub: return add
        if sub < add: return sub

        return None
    def evaluate(self, lst):
        lst = lst.copy()

        while len(lst) > 1:
            index = self.highest_precedence(lst)
            tok = lst[index]

            left = lst[index - 1]
            right = lst[index + 1]

            calculation = None

            match tok.type:
                case TokenType.PLUS: calculation = left.attributes["__add__"](left, right)
                case TokenType.MINUS: calculation = left.attributes["__sub__"](left, right)
                case TokenType.MUL: calculation = left.attributes["__mul__"](left, right)
                #case TokenType.DIV: calculation = left.attributes["__div__"](left, right)

            lst[index] = calculation
            
            lst[index - 1] = None
            lst[index + 1] = None

            lst = [thing for thing in lst if thing is not None]

        return lst[0].tok.val


