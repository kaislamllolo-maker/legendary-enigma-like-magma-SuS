start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))
squares = start*2 
for i in range(start, end + 1):
    even_squares = [x for x in squares if x % 2 == 0]
    odd_squares = [x for x in squares if x % 2 != 0]
print("\nAll square values:", squares)
print("Even square values:", even_squares)
print("Odd square values:", odd_squares)