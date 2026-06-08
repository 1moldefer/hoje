import ast
import operator as op

operators = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
    ast.Pow: op.pow,
    ast.Mod: op.mod,
    ast.USub: op.neg,
    ast.UAdd: op.pos,
}


def _eval(node):
    if isinstance(node, ast.Expression):
        return _eval(node.body)
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError('Valor não suportado')
    if isinstance(node, ast.BinOp):
        left = _eval(node.left)
        right = _eval(node.right)
        op_type = type(node.op)
        if op_type in operators:
            return operators[op_type](left, right)
        raise ValueError('Operador binário não suportado')
    if isinstance(node, ast.UnaryOp):
        operand = _eval(node.operand)
        op_type = type(node.op)
        if op_type in operators:
            return operators[op_type](operand)
        raise ValueError('Operador unário não suportado')
    raise ValueError('Expressão inválida')


def calcular(expr: str):
    expr = expr.strip()
    if not expr:
        raise ValueError('Expressão vazia')
    try:
        tree = ast.parse(expr, mode='eval')
        return _eval(tree)
    except ZeroDivisionError:
        raise
    except Exception as e:
        raise ValueError(f'Erro ao avaliar expressão: {e}')


def repl():
    print('Calculadora — digite uma expressão ou `sair` para encerrar')
    while True:
        try:
            s = input('calc> ')
        except (EOFError, KeyboardInterrupt):
            print('\nSaindo')
            break
        if not s:
            continue
        if s.lower().strip() in ('sair', 'exit', 'quit'):
            print('Saindo')
            break
        try:
            r = calcular(s)
            print(r)
        except Exception as e:
            print(f'Erro: {e}')


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(description='Calculadora simples')
    parser.add_argument('--expr', '-e', help='Avalia a expressão e imprime o resultado')
    args = parser.parse_args()
    if args.expr:
        try:
            print(calcular(args.expr))
        except Exception as e:
            print(f'Erro: {e}')
    else:
        repl()
