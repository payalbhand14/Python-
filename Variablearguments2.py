def Display(*No):
    print(No)
    print(type(No))
    print(len(No))

def main():
    Display(11,90.78,"pune",True)               # hetrogenous

if(__name__ == "__main__"):
    main()