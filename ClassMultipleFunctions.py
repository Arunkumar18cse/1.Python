class MultipleFunctions():
    def Subfields():
        list= ('Machine Learning', 'Neural Networks', 'Vision', 'Robotics', 'Speech Processing', 'Natural Language Processing')
        print("Sub-fields in AI are:") 
        for lis in list:
            print(lis)

    def OddEven():
        num=int(input("Enter a number:"))
        if(num%2==1):
            print(num,"is Odd number")
            res="is Odd number"
        else:
            print(num,"is Even number")
            res="is Even number"

    def Elegible():
        Gender=input("Your Gender:")
        Age=int(input("Your Age:"))
        if(Gender=="Male" and Age>20):
            print("ELIGIBLE")
            Marriage="ELIGIBLE"
        elif(Gender=="Female" and Age>18):
            print("ELIGIBLE")
            Marriage="ELIGIBLE"
        else:
            print("NOT ELIGIBLE")
            Marriage="NOT ELIGIBLE"
        return Marriage

    def percentage():
        Sub1=int(input("Subject1="))
        Sub2=int(input("Subject2="))
        Sub3=int(input("Subject3="))
        Sub4=int(input("Subject4="))
        Sub5=int(input("Subject5="))
        Total=Sub1+Sub2+Sub3+Sub4+Sub5
        print("Total=",Total)
        Per= (Total/500)*100
        print("Percentage=",Per)

    def triangle():
        Height=int(input("Height:"))
        Breadth=int(input("Breadth:"))
        print("Area formula: (Height*Breadth/2)")
        Value= (Height*Breadth)/2
        print("Area of Triangle:",Value)
        Hig1=int(input("Height1:"))
        Hig2=int(input("Height2:"))
        Bre=int(input("Breadth:"))
        print("Perimeter formula: Height1+Height2+Breadth")
        Value1=Hig1+Hig2+Bre
        print("Perimeter of Triangle:",Value1)