# evaluator.py
# Stack-based mathematical expression evaluator

def evaluate_expression(expr):
    """Evaluate a single mathematical expression using a stack."""
    stack = []
    tokens = expr.replace(' ', '').split(',')

    for token in tokens:
        if token.lstrip('-').isdigit():
            stack.append(int(token))
        elif token in ['+', '-', '*', '/']:
            if len(stack) < 2:
                raise ValueError("Invalid expression: not enough operands")
            b = stack.pop()
            a = stack.pop()
            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            elif token == '/':
                if b == 0:
                    raise ZeroDivisionError("Division by zero")
                stack.append(a // b)  # Integer division as per example
        else:
            raise ValueError(f"Invalid token: {token}")

    if len(stack) != 1:
        raise ValueError("Invalid expression: too many values")
    return stack[0]


def main():
    input_file = "input.txt"
    output_file = "output.txt"

    try:
        with open(input_file, 'r') as f:
            expressions = [line.strip() for line in f if line.strip()]

        results = []
        for expr in expressions:
            try:
                result = evaluate_expression(expr)
                results.append(str(result))
            except Exception as e:
                results.append(f"Error: {str(e)}")

        with open(output_file, 'w') as f:
            f.write('\n'.join(results))

        print(f"Evaluation complete. Results saved to {output_file}")

    except FileNotFoundError:
        print(f"Error: {input_file} not found.")
    except Exception as e:
        print(f"Error: {str(e)}")


if __name__ == "__main__":
    main()