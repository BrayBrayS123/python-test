from interpreter.lexer.tokenizer import *
from interpreter.parser.parser import *
from interpreter.evaluator.evaluator import Evaluator

expr: str = "5+-"
tokenized: list[Token] = tokenize(expr)

print(tokenized)

parsed = Parser.parse(tokenized)

evaluator = Evaluator()

evaluated = evaluator.evaluate(parsed)

print(evaluated)