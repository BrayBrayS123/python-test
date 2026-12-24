from interpreter.lexer.tokenizer import *
from interpreter.parser.parser import *
from interpreter.evaluator.evaluator import Evaluator
from interpreter.environment.environment import Environment

environment = Environment()

evaluator = Evaluator(environment)

with open("file.txt") as file:
    for line in file:
        expr: str = line
        tokenized: list[Token] = tokenize(expr)

        parsed = Parser.parse(tokenized)

        evaluated = evaluator.evaluate(parsed)

        print(evaluated)