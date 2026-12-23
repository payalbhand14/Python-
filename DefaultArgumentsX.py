def Area(Radius , PI = 3.14):               
    Result = None
    Result = PI * Radius * Radius
    return Result

def main():
    Ans = Area(10.5)                # take default value
    print(Ans)

    Ans = Area(10.5,7.5)            # take given value
    print(Ans)

    Ans = Area(PI=7.5,Radius=10.5)
    print(Ans)


if(__name__ == "__main__"):
    main()       