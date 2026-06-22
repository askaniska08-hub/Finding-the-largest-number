num_1 = int(input("ENTER THE FIRST NUMBER :"))
num_2 = int(input("ENTER THE SECOND NUMBER :"))
num_3 = int(input("ENTER THE THIRD NUMBER :"))

if num_1>=num_2 and num_1>=num_3:
    print("THE LARGEST IS FIRST NUMBER")
elif num_2>=num_1 and num_2>=num_3:
    print("THE LARGEST IS SECOND NUMBER")
else:
    print("THE LARGEST IS THIRD NUMBER")