lazy from dataclasses import dataclass, field

class TokenType:
    PLUS = sentinel("PLUS")
    MINUS = sentinel("MINUS")
    MUL = sentinel("MUL")
    DIV = sentinel("DIV")
    COMMA = sentinel("COMMA")
    INT = sentinel("INT")
    DECIMAL = sentinel("DECIMAL")
    EQ = sentinel("EQ")
    IDENTIFIER = sentinel("IDENTIFIER")

    EOL = sentinel("EOL", repr="END OF LINE")

    LPAR = sentinel("LPAR")
    RPAR = sentinel("RPAR")
    PARENTHESIS = sentinel("PARENTHESIS")

    CALL = sentinel("CALL")
    TEXT = sentinel("TEXT")

    #KEYWORD
    NONE = sentinel("NONE")
    DEL = sentinel("DEL")

@dataclass
class Token:
    type: TokenType
    val: object = None

    important: bool = field(init=False)

    def __post_init__(self):
        self.important = (self.type == TokenType.IDENTIFIER or self.type == TokenType.PARENTHESIS or self.type == TokenType.CALL) and self.val is not None

    def __repr__(self) -> str:
        return f"{self.type}" + (f": {self.val}" if self.val is not None else "")

    def __eq__(self, other) -> bool:
        return isinstance(other, Token) and self.type == other.type and self.val == other.val

    def isoperatortoken(self):
        return self.type in (TokenType.PLUS, TokenType.MINUS, TokenType.MUL, TokenType.DIV)
EOL = Token(TokenType.EOL)

PLUS = Token(TokenType.PLUS)
MINUS = Token(TokenType.MINUS)
MUL = Token(TokenType.MUL)
DIV = Token(TokenType.DIV)
EQ = Token(TokenType.EQ)
COMMA = Token(TokenType.COMMA)
CALL = Token(TokenType.CALL)
DEL = Token(TokenType.DEL)
LPAR = Token(TokenType.LPAR)
RPAR = Token(TokenType.RPAR)
PARENTHESIS = Token(TokenType.PARENTHESIS)
NONE = Token(TokenType.NONE)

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
            case "(": tokens.append(LPAR)
            case ")": tokens.append(RPAR)
            case ",": tokens.append(COMMA)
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
            case '"':
                idx+=1

                start: int = idx

                while idx < len(text) and text[idx] != '"':
                    idx += 1

                if idx >= len(text): raise Exception("String not terminated.")

                string = text[start:idx]

                tokens.append(Token(TokenType.TEXT, string))
            case _: print("Invalid character:", char)

        idx += 1

    tokens.append(EOL)

    return tokens