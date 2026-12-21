def Muliplication(No1, No2):
    Result = No1 * No2
    return Result

def main():
    No1 = int(input("Enter first number : "))

    No2 = int(input("Enter Second number : "))

    Result = Muliplication(No1, No2)
    print("Multiplication : ",Result)

if(__name__=="__main__"):
    main()    
