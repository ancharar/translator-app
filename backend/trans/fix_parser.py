import ply.yacc as yacc
from lexer import PythonLexer
from ast_nodes import *

class FixedPythonParser:
    def __init__(self):
        self.lexer = PythonLexer()
        self.lexer.build()
        self.tokens = self.lexer.tokens
        self.parser = yacc.yacc(module=self, debug=False, write_tables=False)
    
    def p_program(self, p):
        """program : statements"""
        p[0] = Program()
        p[0].body = [stmt for stmt in p[1] if stmt is not None]
        print(f"SUCCESS: Программа с {len(p[0].body)} операторами")
    
    def p_statements(self, p):
        """statements : statement
                     | statements statement"""
        if len(p) == 2:
            p[0] = [p[1]] if p[1] is not None else []
        else:
            new_stmt = [p[2]] if p[2] is not None else []
            p[0] = p[1] + new_stmt
    
    def p_statement(self, p):
        """statement : simple_statement NEWLINE
                    | compound_statement"""
        if len(p) == 3:
            p[0] = p[1]
        else:
            p[0] = p[1]
    
    def p_simple_statement(self, p):
        """simple_statement : assignment
                           | print_statement"""
        p[0] = p[1]
    
    def p_compound_statement(self, p):
        """compound_statement : if_statement"""
        p[0] = p[1]
    
    def p_assignment(self, p):
        """assignment : IDENTIFIER ASSIGN expression"""
        p[0] = Assignment(p[1], p[3])
        print(f"ASSIGN: {p[1]} = ...")
    
    def p_print_statement(self, p):
        """print_statement : PRINT LPAREN arguments RPAREN"""
        p[0] = Call(Variable('print'), p[3])
        print(f"PRINT: {p[3]}")
    
    def p_if_statement(self, p):
        """if_statement : IF expression COLON suite
                       | IF expression COLON suite ELSE COLON suite
                       | IF expression COLON suite ELIF expression COLON suite
                       | IF expression COLON suite ELIF expression COLON suite ELSE COLON suite"""
        
        if len(p) == 5:
            # if condition: suite
            p[0] = If(p[2], p[4])
            print(f"IF: условие с {len(p[4])} операторами")
        elif len(p) == 8 and p[5] == 'else':
            # if condition: suite else: suite
            p[0] = If(p[2], p[4], p[7])
            print(f"IF-ELSE: тела {len(p[4])}/{len(p[7])} операторов")
        elif len(p) == 8 and p[5] == 'elif':
            # if condition: suite elif condition: suite
            elif_if = If(p[6], p[8])
            p[0] = If(p[2], p[4], [elif_if])
            print(f"IF-ELIF: тело {len(p[4])}, веток: 1")
        else:
            # if condition: suite elif condition: suite else: suite
            elif_if = If(p[6], p[8], p[11])
            p[0] = If(p[2], p[4], [elif_if])
            print(f"IF-ELIF-ELSE: тело {len(p[4])}, веток: 2")
    
    def p_suite(self, p):
        """suite : simple_statement
                | compound_statement"""
        if p[1] is not None:
            p[0] = [p[1]]
        else:
            p[0] = []
    
    def p_expression(self, p):
        """expression : comparison"""
        p[0] = p[1]
    
    def p_comparison(self, p):
        """comparison : term
                     | comparison GT term
                     | comparison LT term
                     | comparison GE term
                     | comparison LE term
                     | comparison EQ term
                     | comparison NE term"""
        if len(p) == 2:
            p[0] = p[1]
        else:
            p[0] = BinaryOp(p[1], p[2], p[3])
    
    def p_term(self, p):
        """term : factor
               | term PLUS factor
               | term MINUS factor"""
        if len(p) == 2:
            p[0] = p[1]
        else:
            p[0] = BinaryOp(p[1], p[2], p[3])
    
    def p_factor(self, p):
        """factor : atom
                 | factor TIMES atom
                 | factor DIVIDE atom"""
        if len(p) == 2:
            p[0] = p[1]
        else:
            p[0] = BinaryOp(p[1], p[2], p[3])
    
    def p_atom(self, p):
        """atom : IDENTIFIER
               | literal
               | LPAREN expression RPAREN"""
        if len(p) == 2:
            if isinstance(p[1], str):
                p[0] = Variable(p[1])
            else:
                p[0] = p[1]
        else:
            p[0] = p[2]
    
    def p_literal(self, p):
        """literal : INTEGER_LITERAL
                  | STRING_LITERAL
                  | TRUE
                  | FALSE"""
        if isinstance(p[1], str) and p[1] in ('True', 'False'):
            p[0] = Literal(p[1] == 'True')
        else:
            p[0] = Literal(p[1])
        print(f"PARSED: {type(p[0]).__name__}")
    
    def p_arguments(self, p):
        """arguments : expression_list
                    | empty"""
        p[0] = p[1] if p[1] is not None else []
    
    def p_expression_list(self, p):
        """expression_list : expression
                          | expression_list COMMA expression"""
        if len(p) == 2:
            p[0] = [p[1]]
        else:
            p[0] = p[1] + [p[3]]
    
    def p_empty(self, p):
        """empty :"""
        p[0] = None
    
    def p_error(self, p):
        if p:
            print(f"SYNTAX ERROR: '{p.value}' (тип: {p.type})")
        else:
            print("SYNTAX ERROR: end of file")
    
    def parse(self, code):
        # Упрощаем код - убираем отступы
        lines = code.split('\n')
        processed_lines = []
        
        for line in lines:
            stripped = line.strip()
            if stripped and not stripped.startswith('#'):
                processed_lines.append(stripped)
        
        simplified_code = '\n'.join(processed_lines)
        print("Упрощенный код для парсинга:")
        print(simplified_code)
        print("---")
        
        result = self.parser.parse(simplified_code, lexer=self.lexer.lexer)
        return result if result is not None else Program()