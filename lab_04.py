import collections
#Задание 1 (иерархическая структура промышленного предприятия)
tree = {
    "Предприятие": ["Производство", "Снабжение", "Финансы"],
    "Производство": ["Цех №1", "Цех №2"],
    "Цех №1": ["Участок сборки"],
    "Снабжение": ["Склад сырья"],
    "Финансы": ["Бухгалтерия"],
    "Цех №2": [],
    "Участок сборки": [],
    "Склад сырья": [],
    "Бухгалтерия": []
}

def get_leaves(tree_dict: dict[str, list[str]], node: str | None = None) -> list[str]:
    """
    Возвращает список подразделений без подчиненных подразделений.
    Args:
       tree_dict(dict[str, list[str]]): словарь иерархии
       node (str | None): текущий узел для обхода; 
       при 1-м вызове None, т.к. начать нужно с корня
    Returns:
       list[str]: список названий подразделений (листов)
     """
    if node is None:
        node = "Предприятие"
    children = tree_dict.get(node, [])
    if not children:
        return [node]
    leaves = []
    for child in children:
        leaves.extend(get_leaves(tree_dict, child))
    return leaves

def tree_height(tree_dict: dict[str, list[str]], node: str = "Предприятие") -> int:
    """
    Рекурсивное определение высоты дерева.
    Args:
       tree_dict: словарь иерархии {подразделение: [список подчиненных]}
       node: название узла, от которого считается высота
    Returns:
       int: высота поддерева. Для листа или отсутствующего узла возвращает 0.
    """
    children = tree_dict.get(node, [])
    if not children:
        return 0
    return 1 + max(tree_height(tree_dict, child) for child in children)

def find_path(tree_dict: dict[str, list[str]] , start: str, target: str, path: list[str] | None = None) -> list[str] | None:
    """Возвращает путь от корня дерева до указанного подразделения.
    Args:
       tree_dict (dict[str, list[str]]): словарь, представляющий дерево
       start (str): название узла,с которого начинается поиск
       target (str): название искомого узла
       path (list[str] | None): текущий накопленный путь
    Returns:
       list[str] | None: список узлов, образующих путь от start до target. Если путь
    отсутствует/start не существует в словаре - None)
    
    """
    if path is None:
        path = [start]
    else:
        path = path + [start]
    
    if start == target:
        return path
    
    if start not in tree_dict:
        return None
    
    for child in tree_dict[start]:
        result_path = find_path(tree_dict, child, target, path)
        if result_path:
            return result_path
    return None

print("Задание 1")
print(f"1. Подразделения без подчиненных: {get_leaves(tree)}")
print(f"2. Высота дерева: {tree_height(tree)}")
path_to_section = find_path(tree, "Предприятие", "Участок сборки")
print(f"3. Путь от 'Предприятие' до 'Участок сборки': {path_to_section}")
print()

#Задание 2 (поиск производственного заказа)

class BSTNode:
    def __init__(self, key: int):
        """Представляет узел двоичного дерева поиска."""
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        """Реализация двоичного дерева поиска."""
        self.root = None

    def insert(self, key: int) -> None:
        """Добавление узла (нового идентификатора).
        Args:
           key (int): уникальный числовой идентификатор производственного заказа,
           который необходимо добавить в дерево
        Returns:
           None: ф-ция возвращает None, так как модифицирует состояние экземпляра класса
        """
        if self.root is None:
            self.root = BSTNode(key)
        else:
            self._insert_recursive(self.root, key)

    def _insert_recursive(self, node: BSTNode, key: int) -> None:
        """Рекурсивно находит свободное место и вставляет новый узел в поддерево.
        Args:
            node (BSTNode): текущий узел, с которого начинается проверка.
           key (int): значение идентификатора, которое необходимо вставить. 
        Returns:
           None: ф-ция ничего не возвращает, так как прикрепляет узел
           к переданному узлу 'node'.

        """
        if key < node.key:
            if node.left is None:
                node.left = BSTNode(key)
            else:
                self._insert_recursive(node.left, key)
        else: 
            if node.right is None:
                node.right = BSTNode(key)
            else:
                self._insert_recursive(node.right, key)

    def find(self, key: int) -> tuple[bool, list[int]]:
        """Поиск идентификатора в дереве с сохранением пути.
        Args:
           key (int): искомый числовой идентификатор.
        Returns:
           tuple[bool, list[int]]: кортеж, содержащий:
           - bool: True, если ключ найден; False, если достигнут пустой узел.
           - list[int]: последовательность посещенных узлов (ключи).
        
        """
        path = []
        current = self.root
        while current is not None:
            path.append(current.key)
            if key == current.key:
                return True, path
            elif key < current.key:
                current = current.left
            else:
                current = current.right
        return False, path

    def height(self, node=None) -> int:
        """ Вычисляет высоту дерева.
        Args:
           node: узел, с которого начинается расчет высоты
        Returns:
           int: количество ребер в самом длинном пути. Возвращает -1, если дерево пустое;
        возвращает 0, если передан узел-лист."""
    
        if node is None:
            node = self.root
        if node is None:
            return -1

        max_h = -1
    
        stack = [(node, 0)]

        while stack:
            current, h = stack.pop()

            if h > max_h:
                max_h = h

        
            if current.right is not None:
                stack.append((current.right, h + 1))
            if current.left is not None:
                stack.append((current.left, h + 1))
            
        return max_h

print("Задание 2")
keys = [40, 20, 60, 10, 30, 50, 70, 25]
bst = BST()
for k in keys:
    bst.insert(k)

found_25, path_25 = bst.find(25)
found_55, path_55 = bst.find(55)

print(f"Поиск 25: Найдено={found_25}, Путь={path_25}")
print(f"Поиск 55: Найдено={found_55}, Путь={path_55}")
print(f"Высота 1-го BST: {bst.height()}")

# 6. Второе BST
bst_degenerate = BST()
for k in sorted(keys): 
    bst_degenerate.insert(k)
print(f"Высота BST (при вставке по возрастанию): {bst_degenerate.height()}")
print("Объяснение: При вставке в отсортированном порядке дерево превращается в связный список. \
Поиск становится линейным O(N) вместо логарифмического O(log N).")
print()

# Задание 3 (граф производственного процесса)


vertices = ["A", "B", "C", "D", "E", "F", "G"]
edges = [
    ("A", "B"), ("A", "C"), ("B", "D"), ("B", "E"), 
    ("C", "E"), ("D", "F"), ("E", "F"), ("D", "B")
]

# 1. Список смежности
adj_list = {v: [] for v in vertices}
for u, v in edges:
    adj_list[u].append(v)

# 2. Матрица смежности
adj_matrix = [[0] * len(vertices) for _ in range(len(vertices))]
vertex_index = {v: i for i, v in enumerate(vertices)}
for u, v in edges:
    adj_matrix[vertex_index[u]][vertex_index[v]] = 1

# 3. Кол-во входящих и исходящих ребер вершины В
in_degree_B = sum(1 for u, v in edges if v == "B")
out_degree_B = len(adj_list["B"])

# 4. Изолированные вершины (нет входящих и нет исходящих)
in_degrees = {v: 0 for v in vertices}
out_degrees = {v: len(adj_list[v]) for v in vertices}
for u, v in edges:
    in_degrees[v] += 1
isolated = [v for v in vertices if in_degrees[v] == 0 and out_degrees[v] == 0]

# 5. Поиск цикла (DFS)
def has_cycle(graph: dict[str, list[str]]) -> bool:
    """ Проверяет с помощью DFS, содержит ли граф цикл
    Args:
       graph (dict[str, list[str]]): граф в виде списка смежности.
       Ключи — вершины, значения — списки вершин, в которые ведут ребра.
    Returns:
       bool: True, если в графе найден хотя бы один цикл; False, если граф ациклический.
    """
    visited = set()
    recursion_stack = set()
    
    def dfs(v:str) -> bool:
        """ Рекурсивно обходит граф в глубину от текущей вершины v, которая была
         только что посещена, в поисках цикла.
         Args:
            v (str): текущий узел, из которого проверяются соседние.
         Returns:
            bool: True, если в данном пути найден цикл; 
            False, если путь из этой вершины пройден до конца без циклов.
         """
        visited.add(v)
        recursion_stack.add(v)
        for neighbor in graph[v]:
            if neighbor not in visited:
                if dfs(neighbor):
                    return True
            elif neighbor in recursion_stack:
                return True
        recursion_stack.remove(v)
        return False

    for v in graph:
        if v not in visited:
            if dfs(v):
                return True
    return False

cycle_exists = has_cycle(adj_list)

print("Задание 3")
print(f"1. Список смежности: {adj_list}")
print(f"2. Матрица смежности:")
for row in adj_matrix:
    print(" ".join(map(str, row)))
print(f"3. Вершина B: входящих={in_degree_B}, исходящих={out_degree_B}")
print(f"4. Изолированные вершины: {isolated}")
print(f"5. Содержит ли граф цикл: {cycle_exists}")
if cycle_exists:
    
    print("Пример цикла: D -> B -> D")
print()


# Задание 4 (определение маршрута (BFS))


def shortest_path(graph: dict[str, list[str]], start: str, end: str) -> tuple[list[str] | None, int]:
    """Поиск кратчайшего пути в невзвешенном графе.
    Args:
       graph (dict[str, list[str]]): граф в виде списка смежности, 
       где ключи - названия операций, значения — доступные переходы.
       start (str): начальная вершина.
       end (str): конечная вершина.
    Returns:
       tuple[list[str] | None, int]: кортеж с результатом:
       - list[str] | None: Список вершин, составляющих кратчайший путь; 
       если путь не существует - None
       - int: Количество переходов (ребер) в этом пути.
       Если путь не существует, возвращает -1.
    """
    if start not in graph or end not in graph:
        return None, -1
    
    queue = collections.deque([[start]])
    visited = {start}
    
    while queue:
        path = queue.popleft()
        node = path[-1]
        
        if node == end:
            return path, len(path) - 1
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)
                
    return None, -1

print("Задание 4")
path_af, dist_af = shortest_path(adj_list, "A", "F")
path_ag, dist_ag = shortest_path(adj_list, "A", "G")
path_fa, dist_fa = shortest_path(adj_list, "F", "A")

print(f"1. Кратчайший маршрут A -> F: {path_af}, переходов: {dist_af}")
print(f"2. Маршрут A -> G существует: {path_ag is not None}")
print(f"3. Маршрут F -> A существует: {path_fa is not None}")
print("4. При обходе графа необходимо хранить множество уже посещённых вершин. \
Без него возникнет бесконечный цикл, при котором будет совершаться обход одних и тех же вершин.")