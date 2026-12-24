lazy from dataclasses import dataclass

class TokenType:
    PLUS = sentinel("PLUS")
    MINUS = sentinel("MINUS")
    MUL = sentinel("MUL")
    DIV = sentinel("DIV")
    INT = sentinel("INT")

@dataclass
class Token:
    type: TokenType
    val: object = None

    def __repr__(self) -> str:
        return f"{self.type}" + (f": {self.val}" if self.val is not None else "")

    def __eq__(self, other) -> bool:
        return isinstance(other, Token) and self.type == other.type and self.val == other.val

    def isoperatortoken(self):
        return self.type in (TokenType.PLUS, TokenType.MINUS, TokenType.MUL, TokenType.DIV)

PLUS = Token(TokenType.PLUS)
MINUS = Token(TokenType.MINUS)
MUL = Token(TokenType.MUL)
DIV = Token(TokenType.DIV)

def tokenize(text):
    idx: int = 0
    char: str = ""
    tokens = []

    while idx < len(text):
        char = text[idx]

        match char:
            case "+": tokens.append(PLUS)
            case "-": tokens.append(MINUS)
            case "*": tokens.append(MUL)
            case "/": tokens.append(DIV)
            case _ if char.isspace(): pass
            case _ if char.isdigit():
                start: int = idx

                while idx < len(text) and text[idx].isdigit():
                    idx+=1

                number = text[start:idx]

                tokens.append(Token(TokenType.INT, int(number)))

                idx-=1
            case _: print("Invalid character:", char)

        idx += 1

    return tokens