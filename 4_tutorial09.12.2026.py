# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def display_info(self):
#         print(f"Name: {self.name}, Age: {self.vozrast}")

# student1 = Student("Go'zal", 20)
# student2 = Student("Go'zal", 20)

# print (student1 == student2)  # This will print False because they are different objects in memory
# print (student1 is student2)  # This will also print False because they are different objects in memory

# student3=student1
# student3.name="Munisa"
# print (student1 == student3)  # This will print True because they refer to the same object in memory
# print (student1 is student3)  # This will also print True because they refer to the same object in memory

# print(student1.name)  # This will print "Munisa" because student3 and student1 refer to the same object
# print(student3.name)  # This will also print "Munisa" because student3 and student1 refer to the same object


# class Teacher:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def display_info(self):
#         print(f"Name: {self.name}, Age: {self.vozrast}")

#     def __eq__(self, other):
#         return self.name == other.name and self.age == other.age

# teacher1 = Teacher("Ali", 30)
# teacher2 = Teacher("Ali", 30)
# teacher3 = Teacher("Olga", 30)

# print(teacher1 == teacher2)  # This will print True because they have the same name and age
# print(teacher1 == teacher3)  # This will print False because they have different names
# print(teacher1 is teacher2)  # This will print False because they are different objects in memory
# print(teacher1 is teacher3)  # This will print False because they are different objects in memory
class Human:
    def __init__(self, v):
        self.age = v
        self.friend = None

me = Human(19)
me.friend = Human(21)
me.friend.friend = Human(25)
me.friend.friend.friend = Human(29) 

class SumAge:
    def __init__(self, person):
        self.person = person
    def sum(self):
        totalAge = 0
        current = self.person
        while current is not None:
            totalAge += current.age
            current = current.friend
        return totalAge


totalAge = SumAge(me)
print (totalAge.sum())  # Output: 94


class AverageAge:
    def __init__(self, person):
        self.person = person
    def sum(self):
        totalAge = 0
        count = 0
        current = self.person
        while current is not None:
            totalAge += current.age
            current = current.friend
        return totalAge/count


class Node:
    def __init__(self, v):
        self.value = v
        self.next = None



class LinkedList:
    def __init__(self, head):
        self.head = head

    def sum(self):
        total = 0
        current = self.head

        while current is not None:
            total += current.value
            current = current.next

        return total


node = Node(1)
node.next = Node(2)
node.next.next = Node(3)

lst = LinkedList(node)

print(lst.sum())