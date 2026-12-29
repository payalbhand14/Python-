Maximum = lambda No1,No2,No3 : No1 if No1 > No2 and No1 > No3 else No2 if No2 > No3 else No3  

def main():
    no1 = int(input("Enter first Number :"))
    no2 = int(input("Enter second Number :"))
    no3 = int(input("Enter Third number :"))
    Result = Maximum(no1,no2,no3)
    print(f"Largest number between {no1},{no2} and {no3} is :",Result)

if __name__ == "__main__":
    main()