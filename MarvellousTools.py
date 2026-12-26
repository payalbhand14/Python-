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