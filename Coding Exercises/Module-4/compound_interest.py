def main():
    try:
        P = float(input("Enter the Principal amount (P): "))
        R = float(input("Enter the Rate of interest (R): "))
        T = float(input("Enter the Time period in years (T): "))

        amount = P * (1 + R / 100) ** T #Here, we can keep the Precedence & Associativity in mind
        amount = P * pow((1 + R / 100), T) #Here, we can keep the Precedence & Associativity in mind
        compound_interest = round(amount, 2) - P
        print(f"The Compound Interest is: {round(compound_interest, 2)}")

    except ValueError:
        return print("Please enter the proper values")

if __name__ == "__main__":
    main()