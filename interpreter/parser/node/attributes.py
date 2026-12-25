lazy from interpreter.parser.node.object import Object
lazy from interpreter.lexer.tokenizer import Token, TokenType

attributes = {
    "__add__": None,
    "__sub__": None,
    "__mul__": None,
    "__div__": None,
    "__str__": None,
    "__repr__": None,
    "__bool__": None,
    "__len__": None
}

int_attributes = {
    "__add__": lambda x, y: Object(Token(TokenType.INT, x.tok.val + y.tok.val), int_attributes) if any(val.tok.type != TokenType.DECIMAL for val in (x, y)) else Object(Token(TokenType.DECIMAL, x.tok.val + y.tok.val), decimal_attributes),
    "__sub__": lambda x, y: Object(Token(TokenType.INT, x.tok.val - y.tok.val), int_attributes) if any(val.tok.type != TokenType.DECIMAL for val in (x, y)) else Object(Token(TokenType.DECIMAL, x.tok.val - y.tok.val), decimal_attributes),
    "__mul__": lambda x, y: Object(Token(TokenType.INT, x.tok.val * y.tok.val), int_attributes) if any(val.tok.type != TokenType.DECIMAL for val in (x, y)) else Object(Token(TokenType.DECIMAL, x.tok.val * y.tok.val), decimal_attributes),
}

decimal_attributes = {
    "__add__": lambda x, y: Object(Token(TokenType.DECIMAL, x.tok.val + y.tok.val), decimal_attributes),
    "__sub__": lambda x, y: Object(Token(TokenType.DECIMAL, x.tok.val - y.tok.val), decimal_attributes),
    "__mul__": lambda x, y: Object(Token(TokenType.DECIMAL, x.tok.val * y.tok.val), decimal_attributes),
    "__div__": lambda x, y: Object(Token(TokenType.DECIMAL, x.tok.val / y.tok.val), decimal_attributes)
}

text_attributes: dict = {
    "__add__": lambda x, y: Object(Token(TokenType.TEXT, x.tok.val + y.tok.val), text_attributes),
    "__mul__": lambda x, y: Object(Token(TokenType.TEXT, x.tok.val * y.tok.val), text_attributes)
}