# Grade Analyzer Program
# CIT-115/115L Python - Prof. Brian Candido - STCC

# 1. Prompt for the person’s name
strStudentName = input("Enter the student's name: ")

# 2. Prompt for four test scores (integers only)
try:
    intTest1 = int(input("Enter test score 1: "))
    intTest2 = int(input("Enter test score 2: "))
    intTest3 = int(input("Enter test score 3: "))
    intTest4 = int(input("Enter test score 4: "))
except ValueError:
    print("Test scores must be whole numbers.")
    raise SystemExit

# 4. Validate that all test scores are non-negative
if intTest1 < 0 or intTest2 < 0 or intTest3 < 0 or intTest4 < 0:
    print("Test scores must be greater than 0.")
    raise SystemExit

# 3. Prompt user to ask if the lowest grade should be dropped
strDropLowest = input("Drop the lowest grade? (Y or N): ").upper()

# 5. Validate drop lowest input
if strDropLowest not in ['Y', 'N']:
    print("Enter Y or N to Drop the Lowest Grade.")
    raise SystemExit

# 6. Compute average based on drop lowest input
intSum = 0
intCount = 0

if strDropLowest == 'Y':
    # Manual comparison to find and drop the lowest score
    if intTest1 <= intTest2 and intTest1 <= intTest3 and intTest1 <= intTest4:
        intSum = intTest2 + intTest3 + intTest4
    elif intTest2 <= intTest1 and intTest2 <= intTest3 and intTest2 <= intTest4:
        intSum = intTest1 + intTest3 + intTest4
    elif intTest3 <= intTest1 and intTest3 <= intTest2 and intTest3 <= intTest4:
        intSum = intTest1 + intTest2 + intTest4
    else:
        intSum = intTest1 + intTest2 + intTest3
    intCount = 3
else:
    intSum = intTest1 + intTest2 + intTest3 + intTest4
    intCount = 4

# 7. Compute average as float
fltAverage = float(intSum) / intCount

# 8. Determine letter grade
if fltAverage >= 97.0:
    strGrade = "A+"
elif fltAverage >= 94.0:
    strGrade = "A"
elif fltAverage >= 90.0:
    strGrade = "A-"
elif fltAverage >= 87.0:
    strGrade = "B+"
elif fltAverage >= 84.0:
    strGrade = "B"
elif fltAverage >= 80.0:
    strGrade = "B-"
elif fltAverage >= 77.0:
    strGrade = "C+"
elif fltAverage >= 74.0:
    strGrade = "C"
elif fltAverage >= 70.0:
    strGrade = "C-"
elif fltAverage >= 67.0:
    strGrade = "D+"
elif fltAverage >= 64.0:
    strGrade = "D"
elif fltAverage >= 60.0:
    strGrade = "D-"
else:
    strGrade = "F"

# 13-14. Output the result with 1 decimal position
print(f"\nGrade Report for {strStudentName}")
print(f"Average Score: {fltAverage:.1f}")
print(f"Letter Grade: {strGrade}")
