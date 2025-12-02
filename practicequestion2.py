# Write a program that takes names of 3 favorite 
# foods from the user and stores them in a list. 
# Then print the list and its length.
# Example:
# Input: Samosa, Pizza, IceCream
# Output: ['Samosa', 'Pizza', 'IceCream']
# Total items: 3

# ans 1
fav_foods = input("Enter your 3 favorite foods, separated by commas: ")
fav_foods_list = [food.strip() for food in fav_foods.split(",")]
print("Your favorite foods are:", fav_foods_list)
print("Total items:", len(fav_foods_list))


# ans 2
food1 = input("Enter your first favorite food: ")
food2 = input("Enter your second favorite food: ")
food3 = input("Enter your third favorite food: ")
fav_foods_list = [food1, food2,food3]
print("Your favorite foods are:", fav_foods_list)
print("Total items:", len(fav_foods_list))


# ans 3
food1 = input("Enter your first favorite food: ")
food2 = input("Enter your second favorite food: ")
food3 = input("Enter your third favorite food: ")
fav_foods_list = []
fav_foods_list.append(food1)
fav_foods_list.append(food2)
fav_foods_list.append(food3)
print("Your favorite foods are:", fav_foods_list)
print("Total items:", len(fav_foods_list))