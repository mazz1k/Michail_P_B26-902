tree = {
"Предприятие": ["Производство", "Снабжение", "Финансы"],
"Производство": ["Цех №1", "Цех №2"],
"Цех №1": ["Участок сборки"],
"Снабжение": ["Склад сырья"],
"Финансы": ["Бухгалтерия"],
"Цех №2": [],
"Участок сборки": [],
"Склад сырья": [],
"Бухгалтерия": [],
}
def get_leaves(tree: dict[str, list[str]], keys: list[str], leaves: list[str]):
    """рекурсивный поиск листьев"""
    if keys == []:
        return leaves
    key = keys[0]
    if tree[key] == []:
        leaves.append(key)
    return get_leaves(tree, keys[1:], leaves)

print(get_leaves(tree, list(tree), []))


def tree_height(tree: dict[str, list[str]], node: str):
    height = 0

    for child in tree[node]:
        child_height = tree_height(tree, child)
        height = max(height, 1 + child_height)

    return height
print(tree_height(tree, "Предприятие"))  




def find_path(tree: dict[str, list[str]], node: str, target: str):
    if node == target:
        return [node]

    for child in tree[node]:
        path = find_path(tree, child, target)

        if path is not None:
            return [node] + path

    return None

print(find_path(tree, "Предприятие", 'Участок сборки'))

            


   


    

