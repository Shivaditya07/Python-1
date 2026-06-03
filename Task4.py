#Convert a list into cubes of numbers(Only convert Odd Numbers).
Cubes = [1, 2, 3, 4, 5, 6, 7, 8 ,9, 10]
for n in Cubes:
    if n % 2 !=0:
        print("The cube value of the Odd Number is: ", n**3)