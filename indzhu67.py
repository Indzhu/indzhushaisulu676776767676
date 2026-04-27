for i in range(1, 11):
    print(i)



    numbers = [1, 2, 3, 4]
print(sum(numbers))



num = 120

if num > 100:
    print("Больше 100")
else:
    print("Меньше или равно 100")




    for i in range(1, 11):
     print (5 * i)


    a, b, c = 3, 7, 1
print(min(a, b, c))




text = "h e l l o"
print(text.replace(" ", ""))


numbers = [1, 2, 3, 4, 6]
count = 0




for n in numbers:
    if n % 2 == 0:
        count += 1

print(count)


text = "hello"
print(text[::-1])



words = ["hi", "hello", "world", "python"]
longest = max(words, key=len)
print(longest)




a = 48
b = 18

while b != 0:
    a, b = b, a % b

print(a)




num = 1234
sum_digits = 0

while num > 0:
    sum_digits += num % 10
    num //= 10

print(sum_digits)






text = "level"

if text == text[::-1]:
    print("Палиндром")
else:
    print("Не палиндром")






    num = 121
original = num
reverse = 0

while num > 0:
    reverse = reverse * 10 + num % 10
    num //= 10

if original == reverse:
    print("Палиндром")
else:
    print("Не палиндром")









