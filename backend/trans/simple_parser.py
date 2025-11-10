from trans.lexer import PythonLexer
from trans.ast_nodes import *


class IndentBlockParser:
    def __init__(self):
        self.lexer = PythonLexer()
        self.lexer.build()
        self.tokens = self.lexer.tokens
        self.lines = []
        self.current_line = 0

    def parse(self, code: str):
        # Убираем пустые строки и комментарии
        lines = code.split('\n')
        self.lines = [line.rstrip() for line in lines if line.strip() and not line.strip().startswith('#')]
        self.current_line = 0

        print("Упрощенный код для парсинга:")
        print('\n'.join(self.lines))
        print("---")

        program = Program()
        while self.current_line < len(self.lines):
            stmt = self.parse_stmt(0)
            if stmt:
                program.body.append(stmt)

        print(f"SUCCESS: Программа с {len(program.body)} операторов")
        return program

    def get_indent(self, line):
        return len(line) - len(line.lstrip(' '))

    # --- Основной парсер операторов ---
    def parse_stmt(self, base_indent):
        if self.current_line >= len(self.lines):
            return None

        line = self.lines[self.current_line]
        indent = self.get_indent(line)
        if indent < base_indent:
            return None  # блок завершился

        stripped = line.strip()
        self.current_line += 1

        # --- Function definition ---
        if stripped.startswith('def '):
            name_params = stripped[4:].split('(')
            name = name_params[0].strip()
            params = name_params[1].split(')')[0].split(',')
            params = [p.strip() for p in params if p.strip()]
            body = self.parse_block(base_indent + 4)
            print(f"PARSED: Function {name} with {len(body)} statements")
            return Function(name, params, body)

        # --- If statement ---
        elif stripped.startswith('if '):
            condition = stripped[3:].rstrip(':').strip()
            body = self.parse_block(base_indent + 4)
            elifs = []
            orelse = []
            while self.current_line < len(self.lines):
                next_line = self.lines[self.current_line]
                next_indent = self.get_indent(next_line)
                next_stripped = next_line.strip()
                if next_indent != base_indent:
                    break
                if next_stripped.startswith('elif '):
                    self.current_line += 1
                    cond = next_stripped[5:].rstrip(':').strip()
                    elif_body = self.parse_block(base_indent + 4)
                    elifs.append(If(self.parse_expr(cond), elif_body))
                elif next_stripped.startswith('else:'):
                    self.current_line += 1
                    orelse = self.parse_block(base_indent + 4)
                else:
                    break
            return If(self.parse_expr(condition), body, elifs, orelse)

        # --- While statement ---
        elif stripped.startswith('while '):
            condition = stripped[len('while '):].rstrip(':').strip()
            condition_expr = self.parse_expr(condition)
            body = self.parse_block(base_indent + 4)
            return While(condition_expr, body)

        # --- Return statement ---
        elif stripped.startswith('return'):
            expr = stripped[6:].strip()
            expr_node = self.parse_expr(expr) if expr else None
            return Return(expr_node)

        # --- Print statement ---
        elif stripped.startswith('print'):
            inner = stripped[6:-1].strip()  # убираем print( )
            expr_node = self.parse_expr(inner)
            return Call(Variable('print'), [expr_node])

        # --- Assignment ---
        elif '=' in stripped:
            var, expr = stripped.split('=', 1)
            expr_node = self.parse_expr(expr.strip())
            return Assignment(var.strip(), expr_node)

        # --- Function call (standalone) ---
        elif '(' in stripped and stripped.endswith(')'):
            name = stripped.split('(')[0].strip()
            args_str = stripped[len(name) + 1:-1].strip()
            args_nodes = []
            if args_str:
                for a in args_str.split(','):
                    args_nodes.append(self.parse_expr(a.strip()))
            return Call(Variable(name), args_nodes)

        return None

    # --- Парсинг блоков (тело функции, if, while и т.д.) ---
    def parse_block(self, base_indent):
        block = []
        while self.current_line < len(self.lines):
            stmt = self.parse_stmt(base_indent)
            if stmt is None:
                break
            block.append(stmt)
        return block

    # --- Парсинг выражений (включая бинарные операции) ---
    def parse_expr(self, expr: str):
        """Парсит простое выражение: строки, числа, переменные, вызовы функций или бинарные выражения."""
        expr = expr.strip()

        # Проверяем по приоритету операторов
        for op in ["<=", ">=", "==", "!=", "<", ">", "+", "-", "*", "/", "%"]:
            if op in expr:
                parts = expr.split(op, 1)
                left = self.parse_expr(parts[0])
                right = self.parse_expr(parts[1])
                return BinaryOp(left, op, right)

        # Строковый литерал
        if (expr.startswith('"') and expr.endswith('"')) or (expr.startswith("'") and expr.endswith("'")):
            return Literal(expr.strip('"').strip("'"))

        # Число
        if expr.replace('.', '', 1).isdigit():
            return Literal(float(expr)) if '.' in expr else Literal(int(expr))

        # Вызов функции
        if '(' in expr and expr.endswith(')'):
            name = expr.split('(')[0].strip()
            args_str = expr[len(name) + 1:-1].strip()
            args = []
            if args_str:
                for a in args_str.split(','):
                    args.append(self.parse_expr(a))
            return Call(Variable(name), args)

        # Обычная переменная
        return Variable(expr)
