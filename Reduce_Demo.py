from functools import reduce

def CheckEven(No):
    return ((No % 2)== 0)

def Increament(No):
    return No + 1

def Addition(A,B):
    return A+B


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