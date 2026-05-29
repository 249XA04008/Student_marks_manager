j=int(input("Enter the number of subjects: "))
mylist=[]
for i in range(j):
    marks=float(input("Enter your marks: "))
    mylist.append(marks)

print("subject", i+1, "marks: ", mylist[i])
print("Total marks: ", sum(mylist))
print("Average marks: ", sum(mylist)/len(mylist))
print("Highest marks: ", max(mylist))
print("Lowest marks: ", min(mylist))
print("Percentage: ", (sum(mylist)/(len(mylist)*100))*100)

if sum(mylist)/len(mylist) >= 90:
    print("Grade: A")
elif sum(mylist)/len(mylist) >= 80:
    print("Grade: B")
elif sum(mylist)/len(mylist) >= 70:
    print("Grade: C")   
elif sum(mylist)/len(mylist) >= 60:
    print("Grade: D")
else:    
    print("Grade: F")
