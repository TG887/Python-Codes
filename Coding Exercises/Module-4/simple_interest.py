# Simple Interest = (P * R * T) / 100
# P = Principal
# R = Rate
# T = Time

def main():
    try:
        P = float(input("Enter the Principal amount (P): "))
        R = float(input("Enter the Rate of interest (R): "))
        T = float(input("Enter the Time period in years (T): "))

        simple_interest = (P * R * T) / 100
        print(f"The Simple Interest is: {simple_interest}")
    except ValueError:
        return print("Please enter the proper values")

if __name__ == "__main__":
    main()