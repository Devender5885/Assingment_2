# Q-1. Your school has the following grading system based upon the marks (M) obtained by a student: 
# If M≤10, the grade will be E. 
# If 11≥M≤20, the grade will be D. 
# If 21≥M≤30, the grade will be C. 
# If 31≥M≤40, the grade will be B. 
# If 41≥M≤50, the grade will be A.

M1 = 54

if (M1>=50):
    print("A")
elif (M1>=41):
    print("B")
elif (M1>=31):
    print("C")
elif (M1>=21):
    print("D")
else:
    print("E")

# Output- A

# Q2- You are provided with a table containing some characters and their corresponding values. Your task will be to find the value from the 
# table corresponding to an input character and return it. 

# P or p - PrepBytes
# Z or z - Zenith
# E or e - Expert Coder  
# D or d - Data Structure

A2 = "E"

if (A2=="P") or (A2=="p"):
    print("PrepBytes")
elif (A2=="Z") or (A2=="z"):
    print("Zenith")
elif (A2=="E") or (A2=="e"):
    print ("Expert Coder")
elif (A2=="D") or (A2=="d"):
    print ("Data Structure")
else:
    print("Not Found")

# Q-3-Take three numbers and print the largest number among them if all of three are same print

A3 = 10
B3 = 18
C3 = 19

if (A3==B3==C3):
else:
    (A3,B3,C3)
print(max(A3,B3,C3))