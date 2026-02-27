print("hii")

print("i'm Gopi Prajapati")
print("my major is computer science")
print("my minor is al/ml with statistics")

print("i am currently working on project called recommendation system")

print("tool list")
print("1st pandas")

print("2nd django")

#1. reverse a string 
text = input("Enter a string: ")
print("reversed:", text[::-1])

#2. Fibonacci Series (First N Numbers)
n = int(input("Enter n: "))
a, b = 0, 1

for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b

#3.find largest in list
numbers = [10, 25, 5, 99, 45]
print("Largest:", max(numbers))
