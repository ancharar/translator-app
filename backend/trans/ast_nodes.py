from abc import ABC, abstractmethod
from typing import List, Optional, Any

class Node(ABC):
    @abstractmethod
    def accept(self, visitor) -> Any:
        pass

class Statement(Node): pass
class Expression(Node): pass

class Program(Node):
    def __init__(self):
        self.body: List[Statement] = []

    def accept(self, visitor) -> Any:
        return visitor.visit_program(self)

class Assignment(Statement):
    def __init__(self, target: str, value: Expression):
        self.target = target
        self.value = value

    def accept(self, visitor) -> Any:
        return visitor.visit_assignment(self)

class BinaryOp(Expression):
    def __init__(self, left: Expression, op: str, right: Expression):
        self.left = left
        self.op = op
        self.right = right

    def accept(self, visitor) -> Any:
        return visitor.visit_binary_op(self)

class Literal(Expression):
    def __init__(self, value: Any):
        self.value = value

    def accept(self, visitor) -> Any:
        return visitor.visit_literal(self)

class Variable(Expression):
    def __init__(self, name: str):
        self.name = name

    def accept(self, visitor) -> Any:
        return visitor.visit_variable(self)

class Call(Expression):
    def __init__(self, func: Expression, args: List[Expression]):
        self.func = func
        self.args = args

    def accept(self, visitor) -> Any:
        return visitor.visit_call(self)

class If(Statement):
    def __init__(
        self,
        test: Expression,
        body: List[Statement],
        elifs: Optional[List["If"]] = None,
        orelse: Optional[List[Statement]] = None,
    ):
        self.test = test
        self.body = body
        self.elifs = elifs or []
        self.orelse = orelse or []

    def accept(self, visitor) -> Any:
        return visitor.visit_if(self)

class Function(Statement):
    def __init__(self, name: str, params: List[str], body: List[Statement]):
        self.name = name
        self.params = params
        self.body = body

    def accept(self, visitor) -> Any:
        return visitor.visit_function(self)

class Return(Statement):
    def __init__(self, value: Optional[Expression] = None):
        self.value = value

    def accept(self, visitor) -> Any:
        return visitor.visit_return(self)

class While(Statement):
    def __init__(self, test: Expression, body: List[Statement]):
        self.test = test
        self.body = body

    def accept(self, visitor) -> Any:
        return visitor.visit_while(self)

class For(Statement):
    def __init__(self, target: str, iter: Expression, body: List[Statement]):
        self.target = target
        self.iter = iter
        self.body = body

    def accept(self, visitor) -> Any:
        return visitor.visit_for(self)

class ASTVisitor(ABC):
    @abstractmethod
    def visit_program(self, node: Program) -> Any: pass
    @abstractmethod
    def visit_assignment(self, node: Assignment) -> Any: pass
    @abstractmethod
    def visit_binary_op(self, node: BinaryOp) -> Any: pass
    @abstractmethod
    def visit_literal(self, node: Literal) -> Any: pass
    @abstractmethod
    def visit_variable(self, node: Variable) -> Any: pass
    @abstractmethod
    def visit_call(self, node: Call) -> Any: pass
    @abstractmethod
    def visit_if(self, node: If) -> Any: pass
    @abstractmethod
    def visit_function(self, node: Function) -> Any: pass
    @abstractmethod
    def visit_return(self, node: Return) -> Any: pass
    @abstractmethod
    def visit_while(self, node: While) -> Any: pass
    @abstractmethod
    def visit_for(self, node: For) -> Any: pass
