def common_elements(list1, list2):
    common = []
    for el in list1:
        if el in list2:
            common.append(el)
    return common


a = [1, 2, 3, 4]
b = [3, 4, 5, 6]
print("Common elements in both lists are:", end=" ")
c = common_elements(a, b)
print(c)
