import threading 

def main():
    print("Inside main  :",threading.get_ident())


if __name__ == "__main__":
    main()