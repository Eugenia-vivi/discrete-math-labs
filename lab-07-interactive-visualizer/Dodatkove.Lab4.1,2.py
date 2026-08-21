import tkinter as tk
from tkinter import messagebox
import math

# ЛОГІЧНІ МНОЖИНИ ДЛЯ ВЕНН-ДІАГРАМИ

class LogicalSet:
    def __init__(self, name):
        self.name = name
        self.region = None  # функція, яка перевіряє належність точки

    def contains(self, p):
        return self.region(p)

    def __invert__(self):
        return LambdaSet(lambda p: not self.contains(p))

    def __or__(self, other):
        return LambdaSet(lambda p: self.contains(p) or other.contains(p))

    def __and__(self, other):
        return LambdaSet(lambda p: self.contains(p) and other.contains(p))

    def __sub__(self, other):
        return LambdaSet(lambda p: self.contains(p) and not other.contains(p))


class LambdaSet(LogicalSet):
    def __init__(self, func):
        self.func = func

    def contains(self, p):
        return self.func(p)


# ВЕНН ДІАГРАМА (2 множини)

class VennDiagramUI:
    def __init__(self, root):
        self.root = root
        self.window = tk.Toplevel(root)
        self.window.title("Діаграма Венна")

        self.canvas = tk.Canvas(self.window, width=600, height=500, bg="white")
        self.canvas.pack()

        # Поле для введення виразу
        self.entry = tk.Entry(self.window, width=50)
        self.entry.pack(pady=5)
        self.entry.insert(0, "A & ~B")  # приклад

        tk.Button(self.window, text="Побудувати", command=self.draw).pack()

    def draw(self):
        expr_text = self.entry.get()

        # Створюємо множини A та B
        A = LogicalSet("A")
        B = LogicalSet("B")

        # Координати кіл
        cA = (230, 250)
        cB = (370, 250)
        r = 140

        A.region = lambda p: (p[0] - cA[0]) ** 2 + (p[1] - cA[1]) ** 2 <= r ** 2
        B.region = lambda p: (p[0] - cB[0]) ** 2 + (p[1] - cB[1]) ** 2 <= r ** 2

        # Парсимо вираз Python'ом
        try:
            expr = eval(expr_text)
        except:
            messagebox.showerror("Помилка", "Неправильний вираз!")
            return

        self.canvas.delete("all")

        # Малюємо кола
        self.canvas.create_oval(cA[0]-r, cA[1]-r, cA[0]+r, cA[1]+r, width=2)
        self.canvas.create_oval(cB[0]-r, cB[1]-r, cB[0]+r, cB[1]+r, width=2)

        self.canvas.create_text(cA[0], cA[1]-r-20, text="A", font=("Arial", 16))
        self.canvas.create_text(cB[0], cB[1]-r-20, text="B", font=("Arial", 16))

        # Зафарбовуємо необхідну область
        for x in range(50, 550, 5):
            for y in range(50, 450, 5):
                p = (x, y)
                if expr.contains(p):
                    self.canvas.create_rectangle(x, y, x+5, y+5, fill="#99ccff", outline="")



# ВІЗУАЛІЗАЦІЯ ВІДНОШЕННЯ (ГРАФ)

class GraphRelationUI:
    def __init__(self, root):
        self.root = root
        self.window = tk.Toplevel(root)
        self.window.title("Граф відношення")

        self.canvas = tk.Canvas(self.window, width=600, height=550, bg="white")
        self.canvas.pack()

        tk.Label(self.window, text="Вершини (через кому):").pack()
        self.entry_nodes = tk.Entry(self.window, width=40)
        self.entry_nodes.pack()
        self.entry_nodes.insert(0, "1,2,3,4")

        tk.Label(self.window, text="Відношення (пари a-b через кому):").pack()
        self.entry_rel = tk.Entry(self.window, width=40)
        self.entry_rel.pack()
        self.entry_rel.insert(0, "1-2,2-3,3-1,3-4")

        tk.Button(self.window, text="Побудувати граф", command=self.draw).pack(pady=5)

    def draw(self):
        self.canvas.delete("all")

        # Зчитуємо вершини
        try:
            nodes = [x.strip() for x in self.entry_nodes.get().split(",")]
        except:
            messagebox.showerror("Помилка", "Невірний формат вершин")
            return

        # Зчитуємо відношення
        try:
            relations = []
            for pair in self.entry_rel.get().split(","):
                a, b = pair.split("-")
                relations.append((a.strip(), b.strip()))
        except:
            messagebox.showerror("Помилка", "Невірний формат відношень")
            return

        n = len(nodes)
        radius = 200
        center = (300, 300)
        pos = {}

        # Розташування по колу
        for i, node in enumerate(nodes):
            angle = 2 * math.pi * i / n
            x = center[0] + radius * math.cos(angle)
            y = center[1] + radius * math.sin(angle)
            pos[node] = (x, y)

            self.canvas.create_oval(x-20, y-20, x+20, y+20, fill="lightyellow")
            self.canvas.create_text(x, y, text=node)

        # Ребра
        for a, b in relations:
            x1, y1 = pos[a]
            x2, y2 = pos[b]
            self.canvas.create_line(x1, y1, x2, y2, arrow=tk.LAST, width=2)


# ВІЗУАЛІЗАЦІЯ ДЕРЕВА

class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class TreeUI:
    def __init__(self, root):
        self.root = root
        self.window = tk.Toplevel(root)
        self.window.title("Дерево")

        self.canvas = tk.Canvas(self.window, width=700, height=600, bg="white")
        self.canvas.pack()

        tk.Label(self.window, text="Введіть дерево у форматі: A(B,C)").pack()
        tk.Label(self.window, text="приклад: A(B(D,E),C(_,F))").pack()

        self.entry = tk.Entry(self.window, width=50)
        self.entry.pack()
        self.entry.insert(0, "A(B(D,E),C(_,F))")

        tk.Button(self.window, text="Побудувати дерево", command=self.draw).pack()

    # Простий рекурсивний парсер
    def parse(self, s):
        s = s.strip()

        if "(" not in s:
            return TreeNode(s)

        root = s[0]
        inside = s[s.index("(")+1 : s.rindex(")")]

        # Ділимо на left, right
        depth = 0
        split = 0
        for i, ch in enumerate(inside):
            if ch == "(":
                depth += 1
            if ch == ")":
                depth -= 1
            if ch == "," and depth == 0:
                split = i
                break

        L = inside[:split]
        R = inside[split+1:]

        left = None if L == "_" else self.parse(L)
        right = None if R == "_" else self.parse(R)

        return TreeNode(root, left, right)

    # Малювання дерева
    def draw_tree(self, node, x, y, dx=120, dy=70):
        if not node:
            return

        self.canvas.create_oval(x-20, y-20, x+20, y+20, fill="#ffeecc")
        self.canvas.create_text(x, y, text=node.val)

        if node.left:
            self.canvas.create_line(x, y, x-dx, y+dy)
            self.draw_tree(node.left, x-dx, y+dy, dx/1.4, dy)

        if node.right:
            self.canvas.create_line(x, y, x+dx, y+dy)
            self.draw_tree(node.right, x+dx, y+dy, dx/1.4, dy)

    def draw(self):
        self.canvas.delete("all")
        tree_str = self.entry.get()
        try:
            root = self.parse(tree_str)
            self.draw_tree(root, 350, 50)
        except:
            messagebox.showerror("Помилка", "Невірний формат дерева!")



# ГОЛОВНЕ МЕНЮ

class MainApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Універсальна система візуалізацій")

        tk.Label(self.root, text="Оберіть режим:", font=("Arial", 16)).pack(pady=10)

        tk.Button(self.root, text="Діаграма Венна", width=30,
                command=lambda: VennDiagramUI(self.root)).pack(pady=5)

        tk.Button(self.root, text="Граф відношення", width=30,
                command=lambda: GraphRelationUI(self.root)).pack(pady=5)

        tk.Button(self.root, text="Дерево", width=30,
                command=lambda: TreeUI(self.root)).pack(pady=5)

        self.root.mainloop()
        
MainApp()

