def main():
    Ans = 0
    try:    
        print("Enter first number :")
        No1 = int(input())

        print("Enter Second number :")
        No2 = int(input())

        Ans = No1 / No2

    except ZeroDivisionError:
        print("Unable to divide by zero")

    except ValueError:
        print("Unable to divide with non-integer value")

    else:        
        print("Division is :",Ans)

if __name__ == "__main__":
    main();    