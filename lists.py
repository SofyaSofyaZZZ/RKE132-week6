import random

shopping_list = ["apples", "bread", "milk", "eggs"]

shopping_list.append("cheese")

shopping_list.extend(["flour", "sugar"])

print("Items on the list:", len(shopping_list))

print("Cheese count:", shopping_list.count("cheese"))

item = "milk"
if item in shopping_list:
    print(item, "is on the list")
else:
    print(item, "is not on the list")

shopping_list.remove("bread")

shopping_list.sort()
print("Sorted list:", shopping_list)

shopping_list.reverse()
print("Reversed list:", shopping_list)

print("Random item:", random.choice(shopping_list))
