Divide = lambda num : list(filter(lambda no : no % 3 == 0 and no % 5 == 0,num))

def main():
    number = list(map(int,input("Enter nuber separated by space :").split()))

    Result = Divide(number)

    print("list of numbers which are divisible by 3 and 5 both :",Result)

if __name__ == "__main__":
    main()    