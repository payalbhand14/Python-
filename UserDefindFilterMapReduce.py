def CheckEven(No):
    return (No % 2 == 0)

def Increament(No):
    return No + 1

def Addition(A,B):
    return A+B

def filterX(Task,Elements):
    Result = []

    for no in Elements:
        Ret = Task(no)

        if(Ret == True):
            Result.append(no)

    return Result   

def mapX(Task,Elements):
    Result = []

    for no in Elements:
        Ret = Task(no)
        Result.append(Ret)

    return Result   

# 3,5,7,9
def reduceX(Task,Elements):
    Ret = 0

    for no in Elements:
        Ret = Task(Ret,no)

    return Ret    
    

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