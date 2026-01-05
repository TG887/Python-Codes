def main():
    try:
        int1 = int(input("Enter the first number: "))
        int2 = int(input("Enter the second number: "))
    except ValueError:
        return print("Invalid input. Please enter integer values.")

    print(f"Addition: {int1 + int2}")
    print(f"Subtraction: {int1 - int2}")
    print(f"Multiplication: {int1 * int2}")
    print(f"Division: {int1 / int2}")

if __name__ == "__main__":
    main()