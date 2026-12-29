FString = lambda Str : list(filter(lambda word : len(word) > 5,Str))

def main():
    string = list(map(str,input("Enter String separated by space :").split()))

    Result = FString(string)

    print("String which having greater than 5 length :",Result)

if __name__ == "__main__":
    main()    
