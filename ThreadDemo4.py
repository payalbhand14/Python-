import threading 

def Demo():
    print("Inside Demo  :",threading.get_ident())

def Hello():
    print("Inside Hello :",threading.get_ident())    

def main():
    print("Inside main  :",threading.get_ident())
    
    t1 = threading.Thread(target=Demo)
    t2 = threading.Thread(target=Hello)

    t1.start()
    t2.start()

if __name__ == "__main__":
    main()