# Calculadora simples

Uso rápido:

- Executar modo interativo (REPL):

```bash
python calculadora.py
```

- Avaliar uma expressão diretamente:

```bash
python calculadora.py --expr "2+3*4"
```

Operadores suportados: `+`, `-`, `*`, `/`, `**`, `%` e parênteses.

Observações:

- A avaliação é feita de forma segura usando parsing de AST, evitando execução arbitrária de código.
- Em caso de expressão inválida ou divisão por zero, uma mensagem de erro será exibida.
