from typing import Optional


class BSTNode:
    """Узел дерева: хранит ключ и ссылки на левого и правого потомка."""

    def __init__(self, key: int):
        self.key = key
        self.left = None   # потомок со ключом меньше
        self.right = None  # потомок со ключом больше


class BST:
    """Двоичное дерево поиска. Хранит только корень, остальное - через ссылки."""

    def __init__(self):
        self.root = None

    def insert(self, key: int):
        """Добавляет ключ с сохранением свойства BST:
        слева меньше, справа больше."""
        new_node = BSTNode(key)
        if self.root is None:
            self.root = new_node
            return
        current = self.root
        while True:
            if key < current.key:
                if current.left is None:
                    current.left = new_node
                    return
                current = current.left
            elif key > current.key:
                if current.right is None:
                    current.right = new_node
                    return
                current = current.right
            else:
                return  # такой идентификатор уже есть (они уникальны)

    def search(self, key: int):
        """Ищет ключ. Возвращает (найден_ли, список посещённых узлов)."""
        path = []
        current = self.root
        while current is not None:
            path.append(current.key)
            if key == current.key:
                return True, path
            if key < current.key:
                current = current.left
            else:
                current = current.right
        return False, path

    def height(self):
        """Высота дерева в рёбрах. У пустого дерева -1, у одного узла 0."""
        return self._height(self.root)

    def _height(self, node: Optional[BSTNode]):
        if node is None:
            return -1
        return 1 + max(self._height(node.left), self._height(node.right))


print("=== Задание 2 ===")
keys = [40, 20, 60, 10, 30, 50, 70, 25]

bst1 = BST()
for k in keys:
    bst1.insert(k)

for target in (25, 55):
    found, path = bst1.search(target)
    print(f"Поиск {target}: найден={found}, посещённые узлы={path}")

print("Высота BST (исходный порядок):", bst1.height())

bst2 = BST()
for k in sorted(keys):
    bst2.insert(k)
print("Высота BST (по возрастанию):", bst2.height())

    