from MarvellousTools import *

CheckEven = lambda No : No % 2 == 0
Increament = lambda No : No + 1
Addition = lambda A,B : A+B    
    

def main():
    Data = [1,2,3,4,5,6,7,8,9]

    print("Input data :",Data)

    FData = list(filterX(CheckEven,Data))  # 2,4,6,8

    print("Data after filter ",FData)

    MData = list(mapX(Increament,FData))  # 3,5,7,9

    print("Data after map :",MData)

    RData = reduceX(Addition,MData)
    print("Data after reduce :",RData)

if __name__ == "__main__":
    main()    