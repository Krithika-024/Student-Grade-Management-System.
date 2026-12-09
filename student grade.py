student_names=input("Enter student name:")
total=500
os=int(input("enter os marks:"))
dbms=int(input("enter dbms marks:"))
aiml=int(input("enter aiml marks:"))
ds=int(input("enter ds marks:"))
toc=int(input("enter toc marks:"))
marks=[os,dbms,aiml,ds,toc]
valid=True
for mark in marks:
   if mark<0 or mark>100:
    valid=False
if valid: 
 final=sum(marks)
 avg=final/5
 if avg>=90:
  grade="o"
 elif avg>=80:
   grade="A+"
 elif avg>=70:
   grade="A"
 elif avg>=60:
   grade="B"
 elif avg>=50:
   grade="C"
 else:
   grade="U"
 print("--Student Result--")
 print("Student name:",student_names)
 print("Total marks:",final)
 print("Average:",avg)
 print("Grade:",grade)
else:
    print("Invalid")
 
