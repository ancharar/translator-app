from lexer import PythonLexer
from parser import PythonParser

# Тестовый код
test_code = """x = 10
y = 20
z = x + y
"""

print("=== ЛЕКСЕР ===")
lexer = PythonLexer()
lexer.build()
tokens = lexer.tokenize(test_code)
for i, tok in enumerate(tokens):
    print(f"{i:2}: {tok.type:15} {repr(tok.value):10} line:{tok.lineno}")

print("\n=== ПАРСЕР ===")
parser = PythonParser()
try:
    ast = parser.parse(test_code)
    if ast and hasattr(ast, 'body'):
        print(f"✅ AST построен! Операторов: {len(ast.body)}")
        for i, stmt in enumerate(ast.body):
            print(f"   {i+1}: {stmt.__class__.__name__}")
    else:
        print("❌ AST пустой или None")
except Exception as e:
    print(f"❌ Ошибка парсинга: {e}")
    import traceback
    traceback.print_exc()