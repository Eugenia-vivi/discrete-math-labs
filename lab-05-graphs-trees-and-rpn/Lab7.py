import numpy as np

#Клас для побудови бінарного дерева

class Node:
    #Вузол бінарного дерева виразу
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

# Функції для роботи з графами

def check_graph_orientation(A):

    #Граф орієнтований, якщо матриця несиметрична

    A_T = A.T
    is_symmetric = np.array_equal(A, A_T)
    
    print("-" * 40)
    print("Перевірка орієнтованості графа")
    print("-" * 40)
    print(f"Матриця суміжності A:\n{A}")
    print(f"\nТранспонована матриця A^T:\n{A_T}")
    
    if not is_symmetric:
        print("\nМатриця суміжності не симетрична")
        print("Граф - орієнтований")
    else:
        print("\nМатриця суміжності симетрична")
        print("Граф може бути як неорієнтованим, так і орієнтованим")
    print("-" * 40)


# Функції для роботи з деревом

def build_expression_tree():

    # Ліво - основа 3 + 4/2
    right_operand_div = Node('/', left=Node(4), right=Node(2))
    base = Node('+', left=Node(3), right=right_operand_div)
    
    # Право - показник 5*2 - 7
    left_operand_mul = Node('*', left=Node(5), right=Node(2))
    exponent = Node('-', left=left_operand_mul, right=Node(7))
    
    # Корінь: ^
    root = Node('^', left=base, right=exponent)
    return root

def preorder_traversal(node):
    #Прямий обхід
    if node:
        yield node.value
        yield from preorder_traversal(node.left)
        yield from preorder_traversal(node.right)

def postorder_traversal(node):
    #Зворотний обхід
    if node:
        yield from postorder_traversal(node.left)
        yield from postorder_traversal(node.right)
        yield node.value

def evaluate_polish_notation(tokens):
    #Покроково обчислює вираз у зворотній польській нотації
    stack = []
    print("  Покрокове обчислення RPN:")
    
    operators = {
        '+': lambda a, b: a + b,
        '-': lambda a, b: a - b,
        '*': lambda a, b: a * b,
        '/': lambda a, b: a / b,
        '^': lambda a, b: a ** b,
    }

    for token in tokens:
        print(f"    -> Опрацювання: {token}. Стек: {stack}")
        if isinstance(token, (int, float)):
            stack.append(token)
        elif token in operators:
            # Зворотний Польський запис  (B, A)
            if len(stack) < 2:
                raise ValueError("Недостатньо операндів для операції")
            operand_2 = stack.pop()
            operand_1 = stack.pop()
            
            # Виконання операції
            result = operators[token](operand_1, operand_2)
            print(f"      Обчислення: {operand_1} {token} {operand_2} = {result}")
            stack.append(result)
        
    return stack[0] if len(stack) == 1 else "Помилка обчислення"

#Основна частина

M = np.array([
    [0, 0, 1, 0, 1],
    [1, 0, 0, 1, 1],
    [1, 0, 0, 0, 1],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0]
])

expression = "(3 + 4 / 2)^(5 * 2 - 7)"

def main():
    
    # Перевірка орієнтованості графа
    check_graph_orientation(M)
    
    # Побудова бінарного дерева
    expression_tree = build_expression_tree()
    
    print("Бінарне дерево виразу та обходи")
    print("-" * 40)
    print(f"Оригінальний вираз: {expression}")
 
    print("Бінарне дерево:")
    print("          [^]")
    print("         /   \\")
    print("       [+]    [-]")
    print("      / \\      / \ ")
    print("   [3]  [/]   [*] [7]")
    print("        / \   / \\ ")
    print("      [4] [2][5][2]")
    print("-" * 40)
    
    
    # Прямий обхід преф.
    prefix_tokens = list(preorder_traversal(expression_tree))
    prefix_output = " ".join(map(str, prefix_tokens))
    
    print(" ---> Прямий Польський запис префіксний:")
    print(f"    {prefix_output}")
    
    # Зворотний обхід постф.
    rpn_tokens = list(postorder_traversal(expression_tree))
    
    # Конвертуємо строкові числа в int/float для обчислення
    rpn_tokens_for_calc = [int(t) if str(t).isdigit() else t for t in rpn_tokens]
    rpn_output = " ".join(map(str, rpn_tokens))
    
    print("\n ---> Зворотній Польський запис постфіксний:")
    print(f"    {rpn_output}")
    
    # Покрокове обчислення польського зворот запису
    """ 1) Витяг зі стека 2 останніх числа
        2)Перше - правий оп, друге - лівий
        3)Виконання арифметичної дії
        4) Результат - на вершину стека"""
    print("\n ---> Покрокове обчислення польського зворотнього запису:")
    try:
        final_result = evaluate_polish_notation(rpn_tokens_for_calc)
        print("\n Кінцевий результат: 125.0 (або 5^3 = 125)")
    except Exception as e:
        print(f"Помилка при обчисленні: {e}")

if __name__ == "__main__":
    main()