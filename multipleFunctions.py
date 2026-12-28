class multipleFunction():
    def BMI():
        BMI=int(input("Enter the BMI Index:"))
        if(BMI<18.5):
            print("Underweight")
            message="Underweight"
        elif(BMI<24.9):
            print("Normal")
            message="Normal"
        elif(BMI<29.9):
            print("Overweight")
            message="Overweight"
        else:
            print("Very Overweight")
            message="Very Overweight"
        return message
    
    def OddEven():
        num=int(input("Enter the Number:"))
        if(num%2==0):
            print("Even Number")
            message="Even Number"
        else:
            print("Odd Number")
            message="Odd Number"
        return message 
    
    def AgeCategory():
        age=int(input("Enter the Age:"))
        if(age<18):
            print("Children")
            cate="Children"
        elif(age<35):
            print("Adult")
            cate="Adult"
        elif(age<59):
            print("Citizen")
            cate="Citizen"
        else:
            print("Senior Citizen")
            cate="Senior Citizen"
        return cate