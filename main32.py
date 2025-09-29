def square_and_filter(start, end):
    squares = [x**2 for x in range(start, end + 1)]

    even_squares = [num for num in squares if num % 2 == 0]
    odd_squares = [num for num in squares if num % 2 != 0]

    print("Even squares:", even_squares)
    print("Odd squares:", odd_squares)

start_range = int(input("Enter the start of the range: "))
end_range = int(input("Enter the end of the range: "))

square_and_filter(start_range, end_range)