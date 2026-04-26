from parser import Module, FunctionDef, Block

class SymbolTable:
    def __init__(self):
        self.functions = []

class SemanticAnalyzer:
    def __init__(self):
        self.symtab = SymbolTable()

    def analyze(self, ast_node):
        """Walk the AST to extract semantic information into the SymbolTable."""
        self._visit(ast_node)
        return self.symtab

    def _visit(self, node):
        if isinstance(node, Module):
            for child in node.body:
                self._visit(child)
                
        elif isinstance(node, FunctionDef):
            # Record that this function is defined within the codebase scope
            self.symtab.functions.append(node.name)
            self._visit(node.body)
            
        elif isinstance(node, Block):
            for child in node.statements:
                self._visit(child)
                
        # Statements are ignored for semantic analysis as we only care about definitions for now.
