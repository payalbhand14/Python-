def CheckEven(No):
    return ((No % 2)== 0)

def Increament(No):
    return No+1


def main():
    Data = [1,2,3,4,5,6]

    print("Input data :",Data)

    FData = list(filter(CheckEven,Data))

    print("Data after filter :",FData)

    MData = list(map(Increament,FData))

    print("Data after map :",MData)

if __name__ == "__main__":
    main()