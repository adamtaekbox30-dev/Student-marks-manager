print(">>>>>>STUDENT REPORT CARD<<<<<<")
# STUDENT 1
name1 = input("Whats your name?")
maths1 = int(input("What's your marks in math?"))
physics1 = int(input("What's your marks in physics?"))
chemistry1 = int(input("What's your marks in chemistry?"))
print()

# STUDENT 2
name2 = input("Whats your name?")
maths2 = int(input("What's your marks in math?"))
physics2 = int(input("What's your marks in physics?"))
chemistry2 = int(input("What's your marks in chemistry?"))
print()

# STUDENT 3
name3 = input("Whats your name?")
maths3 = int(input("What's your marks in math?"))
physics3 = int(input("What's your marks in physics?"))
chemistry3 = int(input("What's your marks in chemistry?"))
print()

# MARKS STORAGE
Std1 = [maths1, physics1, chemistry1]
Std2 = [maths2, physics2, chemistry2]
Std3 = [maths3, physics3, chemistry3]
print()
names = [name1, name2, name3]
maths = [maths1, maths2, maths3]
physics = [physics1, physics2, physics3]
chemistry = [chemistry1, chemistry2, chemistry3]
marks = [Std1, Std2, Std3]
choice1 = str(input("You want the average of which Student?[1, 2, 3 or all]"))

def calculate_average(marks, choice1):
    if choice1 == "1":
       avg1 =  sum(marks[0])/len(marks[0])
       return avg1
    elif choice1 == "2":
       avg2 =  sum(marks[1])/len(marks[1])
       return avg2
    elif choice1 == "3":
       avg3 =  sum(marks[2])/len(marks[2])
       return avg3
    elif choice1 == "all":
         avg1 = sum(marks[0])/len(marks[0])
         avg2 = sum(marks[1])/len(marks[1])
         avg3 = sum(marks[2])/len(marks[2])
         average = (avg1,avg2, avg3)
         return average
    else:
        return ("Invalid")
results = (calculate_average(marks, choice1))

def get_grade(Average):
    if Average >= 90:
        return  ('A') 
    elif Average >= 80:
        return  ('B')
    elif Average >= 70:
        return  ('C')
    elif Average >= 60:
        return  ('D')
    else:
        return  ('F')

if results == "Invalid":
    print("Invalid student choice")

elif choice1 == "all":
    print(round(results[0], 2))
    print(round(results[1], 2))
    print(round(results[2], 2))
    print(get_grade(results[0]))
    print(get_grade(results[1]))
    print(get_grade(results[2]))
else:
    print(round(results, 2))
    print(get_grade(results))
  
