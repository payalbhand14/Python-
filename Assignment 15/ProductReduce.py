from functools import reduce


Product = lambda num : reduce(lambda No1,No2 : No1 * No2 , num)

def main():
    number = list(map(int , input("Enter number separated by space :").split()))

    Result = Product(number)

    print("Product of numbers :",Result)

if __name__ == "__main__":
    main()  