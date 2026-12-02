# # num = 3
# # word = "hello"
# # float_num = 3.14
# # list1 = [1, 2, 3, 'xhoh']
# # tuple1 = (1, 2, 3, 'xhoh')
# # set1 = {1, 2, 3, 'xhoh'}
# # dict1 = {'name': 'John', 'age': 25, 'courses': ['Math', 'CompSci']}

# # train1 = {"person1": "John", "person2": "Jane", "person3": "Jack"}

# # student0 ={'name':'John', 'age': 25, 'courses': ['Math', 'CompSci']}

# # student1 = dict()
# # student1['name'] = 'John'
# # student1['age'] = 25
# # student1['courses'] = ['Math', 'CompSci']


# # keys = ["Math", "English", "History"]
# # marks = dict()
# # for item in keys:
# #     marks[item] = 0
# # print(marks)

# # print(marks['Math'])
# # marks["Math"] = 100
# # marks["English"] = 90
# # marks["History"] = 80

# # print(marks)
# # del marks["English"]
# # print(marks)

# # marks.pop("History")
# # print(marks)
# # # #page 8 in the lecture notes 
# # # raw_grades = [("Sarah", 90), ("Billy", 85)]
# # # gradebook = {}
# # # for name, grade in raw_grades:
# # #     gradebook[name] = grade

# # # print(gradebook)



# # # #challenge
# # keys = ["Math", "English", "History"]
# # your_dict = dict()
# # for item in keys:
# #     your_dict[item] = int( input("Enter your mark for " + item + ": "))

# # average = sum(your_dict.values()) / len(your_dict)

# #COMPREHENSIONS

# n=6
# # {result for each_item in collection}
# squares = [x**2 for x in range(n+1)]





# # LIST version []
def name_starts_with_a(names):
    a_names = []
    for name in names:
        if name.startswith("A"):
            a_names.append(name)
    print(a_names)

name_starts_with_a(["Ali", "Sara", "Aziza", "Mike"])
name_starts_with_a(["Test", "Shohruh", "Munisa", "Mike"])
name_starts_with_a(["Go'zal", "Salohiddin", "Aziza", "Mike"])

def goodbye(name):
    print(f"Goodbye, {name}!")
    print("See you later!")
    print("Have a great day!")

goodbye("Alice")
goodbye("Bob")
goodbye("Charlie")

# names = ["Ali", "Sara", "Aziza", "Mike"]
# a_names = []
# for name in names:
#     if name.startswith("A"):          
#         print(type(name))
#         a_names.append(name)

# names = ["Test", "Shohruh", "Munisa", "Mike"]
# a_names = []
# for name in names:
#     if name.startswith("A"):          
#         print(type(name))
#         a_names.append(name)

# # def name_with_A():

# #     names = ["Ali", "Sara", "Aziza", "Mike"]
# #     a_names = []

# #     for name in names:
# #         if name.startswith("A"):
# #             print(type(name))
# #             a_names.append(name)


# # # COMPREHENSION LIST version with text []
# # names = ["Ali", "Sara", "Aziza", "Mike"]
# # a_names = [name for name in names if name.startswith("A")]
# # print(a_names)


# # n=4
# # squares = list()
# # for x in range(n+1):
# #     squares.append(x**2)
    
# # # comprehension version for lists []
# # squares = [x**2 for x in range(n+1)]

# # #SET version {}
# # squares = set()
# # for x in range(n+1):
# #     squares.add(x**2)
# # # comprehension version
# # squares = {x**2 for x in range(n+1)}

