# Calculate area of triangle where sides of triangle are a, b, c
# For this first calculate the Semi Perimeter (s) = (a + b + c)/2
# area = square root of (s * (s-a) * (s-b) * (s-c))

def main():
    try:
        a = float(input("Enter length of side a: "))
        b = float(input("Enter length of side b: "))
        c = float(input("Enter length of side c: "))

        s = (a +b + c)/2
        area = (s*(s-a)*(s-b)*(s-c)) ** 0.5
        print(area)
    except ValueError:
        return print("Please enter the proper values")
    
if __name__ == "__main__":
    main()