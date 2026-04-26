import tkinter as tk
from tkinter import messagebox

students = []

# 🔹 Add Student
def add_student():
    name = name_entry.get()
    try:
        marks = int(marks_entry.get())
    except:
        messagebox.showerror("Error", "Enter valid marks!")
        return

    if name == "":
        messagebox.showwarning("Warning", "Name cannot be empty!")
        return

    students.append({"name": name, "marks": marks})
    messagebox.showinfo("Success", "Student added!")

    name_entry.delete(0, tk.END)
    marks_entry.delete(0, tk.END)
    view_students()


# 🔹 View Students
def view_students():
    listbox.delete(0, tk.END)
    for s in students:
        listbox.insert(tk.END, f"{s['name']} - {s['marks']}")


# 🔹 Search Student
def search_student():
    name = name_entry.get().lower()
    for s in students:
        if s["name"].lower() == name:
            messagebox.showinfo("Found", f"{s['name']} - {s['marks']}")
            return
    messagebox.showerror("Not Found", "Student not found!")


# 🔹 Delete Student
def delete_student():
    name = name_entry.get().lower()
    for s in students:
        if s["name"].lower() == name:
            students.remove(s)
            messagebox.showinfo("Deleted", "Student removed!")
            view_students()
            return
    messagebox.showerror("Error", "Student not found!")


# 🔹 Average Marks
def average_marks():
    if not students:
        messagebox.showwarning("Warning", "No data!")
        return

    avg = sum(s["marks"] for s in students) / len(students)
    messagebox.showinfo("Average", f"Average Marks: {avg:.2f}")


# 🔹 GUI Window
root = tk.Tk()
root.title("Student Management System")
root.geometry("400x400")

# 🔹 Labels & Entries
tk.Label(root, text="Name").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Marks").pack()
marks_entry = tk.Entry(root)
marks_entry.pack()

# 🔹 Buttons
tk.Button(root, text="Add Student", command=add_student).pack(pady=5)
tk.Button(root, text="View Students", command=view_students).pack(pady=5)
tk.Button(root, text="Search Student", command=search_student).pack(pady=5)
tk.Button(root, text="Delete Student", command=delete_student).pack(pady=5)
tk.Button(root, text="Average Marks", command=average_marks).pack(pady=5)

# 🔹 Listbox
listbox = tk.Listbox(root, width=40)
listbox.pack(pady=10)

