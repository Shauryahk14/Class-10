# nested conditional statment
medical_cause = input("input your medical cause Y or N:")
attendance = int(input("input your attendance:"))
if medical_cause == "Y":
    print("you are allowed")
else:
    if attendance >= 75:
        print("you are allowed")
    else:
        print("you are not allowed")
        