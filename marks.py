mark=int(input("Enter your mark: "))
if mark < 0 or mark > 100:
    print("invalid mark")
elif mark >=75:
    print("Distinction")
elif mark >=50:
    print("Pass")
else:
    print("Fail")    