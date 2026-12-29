
import ast


class CodeImprover(ast.NodeTransformer):
    """Apply safe, basic improvements to Python code."""

    def visit_Module(self, node):
        self.generic_visit(node)

        # Add a module docstring if missing
        if not (
            node.body
            and isinstance(node.body[0], ast.Expr)
            and isinstance(node.body[0].value, (ast.Str, ast.Constant))
            and isinstance(node.body[0].value, ast.Constant)
            and isinstance(node.body[0].value.value, str)
        ):
            node.body.insert(
                0,
                ast.Expr(
                    value=ast.Constant(
                        value="Python program with basic improvements."
                    )
                )
            )

        return node

    def visit_FunctionDef(self, node):
        self.generic_visit(node)

        # Add a docstring if missing
        if not ast.get_docstring(node):
            node.body.insert(
                0,
                ast.Expr(
                    value=ast.Constant(
                        value=f"Describe what {node.name} does."
                    )
                )
            )

        return node

    def visit_AsyncFunctionDef(self, node):
        self.generic_visit(node)

        if not ast.get_docstring(node):
            node.body.insert(
                0,
                ast.Expr(
                    value=ast.Constant(
                        value=f"Describe what {node.name} does."
                    )
                )
            )

        return node


def improve_code(code):
    """Generate a safer, formatted code improvement suggestion."""

    try:
        tree = ast.parse(code)

        improved_tree = CodeImprover().visit(tree)

        ast.fix_missing_locations(improved_tree)

        improved_code = ast.unparse(improved_tree)

        return improved_code + "\n", None

    except SyntaxError:
        return None, "Fix syntax errors before improving the code."

    except Exception as error:
        return None, f"Could not improve code: {error}"
