#python Demo.py 21 7
import sys

def main():
    if(len(sys.argv)!=3):
        print("Invalid number of arguments")
        return

    No1 = int(sys.argv[1])
    No2 = int(sys.argv[2])

    Ans = No1 / No2

    print("Division is :",Ans)

if __name__ == "__main__":
    main();    