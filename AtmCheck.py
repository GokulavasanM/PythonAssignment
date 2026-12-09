CorrectPin=5972
def CheckPin(EnteredPin=0):
    if  CorrectPin== EnteredPin:
        return True
    else:
        return False


def BankFunc(ActionType="",EnteredPin=0):
    EnteredPin = int(input("Enter Pin Number:"))
    ActionType = input("Choose an action (balance or withdraw): ")
    ActionType = ActionType.lower()
    result=CheckPin(EnteredPin)
    if result == True and ActionType == "balance":
        print("Balance")
    elif result == True and ActionType == "withdraw":
        print("Withdraw")
    else:
        print("Incorrect PIN, access denied.")
BankFunc()


