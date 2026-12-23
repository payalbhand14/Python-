def Area(PI = 3.14,Radius):            # error...............    # default arguments should be at the end   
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