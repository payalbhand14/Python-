import time
import threading

def SumEven(No):
    Sum = 0

    print("SumEven thread stared...")
    for i in range(2,No,2):
        Sum = Sum + i

    print("Sum of even elements : ",Sum)

def SumOdd(No):
    Sum = 0

    print("SumOdd thread stared...")
    for i in range(1,No,2):
        Sum = Sum + i

    print("Sum of odd elements : ",Sum)

def main():
    print("Main thread started..")

    start_time = time.perf_counter()

    t1 = threading.Thread(target=SumEven,args=(900000,))
    t2 = threading.Thread(target=SumOdd,args=(900000,))

    t1.start()
    t2.start()

    end_time = time.perf_counter()

    print(f"Time required : {end_time-start_time:.4f}")
    print("Main thread terminated..")

if __name__ == "__main__":
    main()