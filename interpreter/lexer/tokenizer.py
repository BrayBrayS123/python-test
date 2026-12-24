lazy from dataclasses import dataclass

class TokenType:
    PLUS = sentinel("PLUS")
    MINUS = sentinel("MINUS")
    MUL = sentinel("MUL")
    DIV = sentinel("DIV")
    INT = sentinel("INT")
    DECIMAL = sentinel("DECIMAL")
    EQ = sentinel("EQ")
    IDENTIFIER = sentinel("IDENTIFIER")

    #KEYWORD

    DEL = sentinel("DEL")

@dataclass
class Token:
    type: TokenType
    val: object = None

    important = (isinstance(val, str | int | float | bool) and type == TokenType.IDENTIFIER)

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
EQ = Token(TokenType.EQ)
DEL = Token(TokenType.DEL)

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
            case "=": tokens.append(EQ)
            case _ if char.isspace(): pass
            case _ if char.isdigit() or char == ".":
                start: int = idx

                while idx < len(text) and (text[idx].isdigit() or text[idx] == "."):
                    idx+=1

                number = text[start:idx]

                try:
                    num = float(number)
                except ValueError:
                    raise Exception(f"Invalid number '{number}'") from None

                calc = int(num) if num.is_integer() else num
                ttype = TokenType.INT if isinstance(num, int) else TokenType.DECIMAL

                tokens.append(Token(ttype, calc))

                idx-=1
            case _ if char.isalnum():
                start: int = idx

                while idx < len(text) and text[idx].isalnum():
                    idx+=1

                identifier = text[start:idx]

                match identifier:
                    case "del": tokens.append(Token(TokenType.DEL))
                    case _: tokens.append(Token(TokenType.IDENTIFIER, identifier))

                idx-=1
            case _: print("Invalid character:", char)

        idx += 1

    return tokens