import sys

n1=int(sys.argv[1])
n2=int(sys.argv[3])
n3=int(sys.argv[5])
o1 = "+"
o2 = "-"
o3 = "*"

print("\n--------------------CALCULATOR--------------------\n")

if   sys.argv[2] == o1 and sys.argv[4] == o1:
    print(n1+n2+n3)
elif sys.argv[2] == o3 and sys.argv[4] == o3:
    print(n1*n2*n3)
elif sys.argv[2] == o2 and sys.argv[4] == o2:
    print(n1-n2-n3)
elif sys.argv[2] == o1 and sys.argv[4] == o2:
    print(n1+n2-n3)
elif sys.argv[2] == o2 and sys.argv[4] == o1:
    print(n1-n2+n3)
elif sys.argv[2] == o1 and sys.argv[4] == o3:
    print(n1+n2*n3)
elif sys.argv[2] == o3 and sys.argv[4] == o1:
    print(n1*n2+n3)
elif sys.argv[2] == o2 and sys.argv[4] == o3:
    print(n1-n2*n3)
elif sys.argv[2] == o3 and sys.argv[4] == o2:
    print(n1*n2-n3)
elif sys.argv[2] == o1:
    print(n1+n2)
elif sys.argv[2] == o2:
    print(n1-n2)
elif sys.argv[2] == o3:
    print(n1*n2)
else:
    print(f"U can only use operators like [+,-,*] not your imagination!!!")