import threading 

def Demo():
    print("Inside Demo  :",threading.get_ident())


def main():
    print("Inside main  :",threading.get_ident())

    Demo()


if __name__ == "__main__":
    main()