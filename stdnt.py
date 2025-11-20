import sys

if len(sys.argv) == 0:
    script_name = sys.argv[0]
    name = sys.argv[1]
    rollno = sys.argv[2]
    print("user provided input values:")
else:
    script_name = sys.argv[0]
    name = "veeresh"
    rollno = "101"
    print("No input given - using default values:")

print("script Name:", script_name)
print("Student Name:", name)
print("Roll Number:", rollno)
