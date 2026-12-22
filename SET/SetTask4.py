#create school data school has 3 std 10 11 12 every std has 5 students
std10 = {"ram","shyam","amit","sumit","jaya"}
std11 = {"jay","amit","kunal","neha","divya"}
std12 = {"rajvi", "priya","amit","neha","krishna"}


#1)find common name student from all std
common_students = std10.intersection(std11).intersection(std12)
print("Common students in all standards:", common_students)

#2) give all students name
all_students = std10.union(std11).union(std12)
print("All students in the school:", all_students)

#3))give only unique students name
unique_students = std10.symmetric_difference(std11).symmetric_difference(std12)
print("Unique students in the school:", unique_students)
