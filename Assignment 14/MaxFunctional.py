Maximum = lambda No1,No2 : No1 if No1 > No2 else No2

def main():
    no1 = int(input("Enter first Number :"))
    no2 = int(input("Enter second Number :"))
    Result = Maximum(no1,no2)
    print(f"Maximum number between {no1} and {no2} is :",Result)

if __name__ == "__main__":
    main()