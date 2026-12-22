from functools import reduce

CheckEven =lambda No : ((No % 2)== 0)

Increament = lambda No : No + 1

Addition = lambda A,B : A+B


def main():
    Data = [1,2,3,4,5,6]

    print("Input data :",Data)

    FData = list(filter(CheckEven,Data))

    print("Data after filter :",FData)

    MData = list(map(Increament,FData))

    print("Data after map :",MData)

    RData = reduce(Addition, MData)

    print("Data after reduce :",RData)

if __name__ == "__main__":
    main()