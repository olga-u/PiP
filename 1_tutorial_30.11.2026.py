####################################
#TUTORIAL MATERIAL 30 OCTOBER 2026
####################################
# # nums=[1,2,2,4]
# # names = ["Go'zal", "Salohiddin"]

# # print (nums)
# # print (names)

# # print(nums[0])
# # names.append("Shohruh")
# # print(names)

# # st_name = input("Enter name: ")
# # names.append(st_name)
# # print(names)

# # names.append(input("Enter name: "))

# # n = int(input("Enter num"))
# prods = []
# # i is 0

# for i in range(3): 
#     row = []
#     for j in range(4):
#         row.append((i+1)*(j+1))
#     prods.append(row)

# print(prods)

# # [[1, 2, 3, 4],
# # [2, 4, 6, 8],
# # [3, 6, 9, 12]]

# for i in range (5):
#     print (i)
#     for j in range (3):
#         print ("row", j)

n = 3
prods = []
for i in range (3):
    row=[]
    for j in range (3):
        row.append((i+1)*(j+1))       
    prods.append(row)
        
print (prods)

my_list = ["Ali", "Bali", "Vali", "True"]
my_list.append("Cool")
print(my_list)
extract = my_list[1]
print(my_list[3])
print(extract)

print(my_list[1:3])

for person in my_list:
    person == 12
    print ("my acq ", person)

my_list[3] = "Gozal"
print (my_list)
my_list.pop(4)
print(my_list)

assessment = list()
assessment.append(["component1", 10])
assessment.append(["component2", 10])
assessment.append(["component3", 80])
print(assessment)

# [
#  ['component1', 10], 
#  ['component2', 10], 
#  ['component3', 80]
# ]

print("Printing fictional assessment")
print(assessment[1])
print(assessment[1][0])

my_list = ["Ali", "Bali", "Vali", "True"]

value_tuple = tuple(my_list)
print(value_tuple)

my_order = ("bread", 2, "tea", 1)
extract_order = my_order[0]

print(extract_order)
print(my_order[1:3])

new_tuple=my_order[1:3]
print ("new", new_tuple)
print("old", my_order)


my_set = {"goodbye", 10, False}
my_set.add("hi again")
print (my_set)


your_set = set()
for i in range(10):
    if i % 2 == 0:
        your_set.add("even")
    else:
        your_set.add("odd")

set1 = {1, 2, 3}
set2 = {2, 3, 4}

print(set1 & set2)
print(set1 | set2)
print(set1 ^ set2)
print(set1 - set2)

python = {"Shohruh", "Gozal", "Salohiddin"}
club = {"Shohruh", "Gozal", "Munisa"}
print(python|club)
















