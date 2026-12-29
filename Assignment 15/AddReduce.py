from functools import reduce

Addition = lambda num : reduce(lambda No1 , No2 : No1 + No2 ,num)

def main():
    number = list(map(int,input("Enter numbers separated by space :").split()))

    Result = Addition(number)

    print("Addition of list numbers is:",Result)

if __name__ == "__main__":
    main()    