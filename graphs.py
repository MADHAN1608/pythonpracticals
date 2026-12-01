
import matplotlib.pyplot as plt

# Get the number of students
n = int(input("Enter the number of students: "))

names = []
marks = []

# Get student names and marks
for i in range(n):
    name = input(f"Enter the name of student {i+1}: ")
    mark = float(input(f"Enter the marks of {name}: "))

    names.append(name)
    marks.append(mark)

# 1. Line Graph
plt.figure(figsize=(8, 5))
plt.plot(names, marks, marker='o', color='blue',
         linestyle='-', linewidth=2)

plt.title("Students' Marks - Line Graph")
plt.xlabel("Student Names")
plt.ylabel("Marks")
plt.grid(True)
plt.show()

# 2. Bar Chart with different colors
colors = ['red', 'green', 'blue', 'orange', 'purple',
          'yellow', 'pink', 'cyan', 'brown', 'lime']

plt.figure(figsize=(8, 5))
plt.bar(names, marks, color=colors[:n] if n <= len(colors)
        else [colors[i % len(colors)] for i in range(n)])

plt.title("Students' Marks - Bar Chart")
plt.xlabel("Student Names")
plt.ylabel("Marks")
plt.show()

# 3. Pie Chart
plt.figure(figsize=(7, 7))
plt.pie(marks, labels=names, autopct='%1.1f%%',
        startangle=90)

plt.title("Percentage Distribution of Students' Marks")
plt.show()

# 4. Scatter Plot
plt.figure(figsize=(8, 5))
plt.scatter(names, marks, color='red', marker='o',
            s=100)

plt.title("Students' Marks - Scatter Plot")
plt.xlabel("Student Names")
plt.ylabel("Marks")
plt.grid(True)
plt.show()
