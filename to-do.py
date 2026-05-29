import tkinter as tk
from tkinter import messagebox

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Modern To-Do List")
        self.root.geometry("450x550")
        self.root.configure(bg="#f4f4f9")
        self.root.resizable(False, False)

        # Title Label
        self.title_label = tk.Label(
            root, text="My Tasks", font=("Helvetica", 24, "bold"), 
            bg="#f4f4f9", fg="#333333"
        )
        self.title_label.pack(pady=20)

        # --- INPUT FRAME ---
        self.input_frame = tk.Frame(root, bg="#f4f4f9")
        self.input_frame.pack(pady=10)

        # Task Entry Box
        self.task_entry = tk.Entry(
            self.input_frame, font=("Helvetica", 14), width=22,
            bd=0, highlightthickness=1, highlightbackground="#cccccc"
        )
        self.task_entry.grid(row=0, column=0, padx=5, ipady=5)
        self.task_entry.bind("<Return>", lambda event: self.add_task()) # Add task on Enter key

        # Add Button
        self.add_button = tk.Button(
            self.input_frame, text="Add", font=("Helvetica", 11, "bold"),
            bg="#2ec4b6", fg="white", bd=0, width=8, cursor="hand2",
            activebackground="#259e92", activeforeground="white",
            command=self.add_task
        )
        self.add_button.grid(row=0, column=1, padx=5, ipady=4)

        # --- LIST FRAME (with Scrollbar) ---
        self.list_frame = tk.Frame(root, bg="#f4f4f9")
        self.list_frame.pack(pady=15)

        self.scrollbar = tk.Scrollbar(self.list_frame, orient=tk.VERTICAL)
        
        # Task Listbox
        self.task_listbox = tk.Listbox(
            self.list_frame, font=("Helvetica", 13), width=35, height=14,
            bd=0, bg="white", fg="#333333", selectbackground="#ff9f0a", 
            selectforeground="white", yscrollcommand=self.scrollbar.set,
            highlightthickness=1, highlightbackground="#e0e0e0"
        )
        
        self.scrollbar.config(command=self.task_listbox.yview)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.task_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # --- BUTTONS FRAME ---
        self.action_frame = tk.Frame(root, bg="#f4f4f9")
        self.action_frame.pack(pady=10)

        # Delete Selected Button
        self.delete_button = tk.Button(
            self.action_frame, text="Delete Selected", font=("Helvetica", 10, "bold"),
            bg="#ca3e3e", fg="white", bd=0, width=16, cursor="hand2",
            activebackground="#a33232", activeforeground="white",
            command=self.delete_task
        )
        self.delete_button.grid(row=0, column=0, padx=10, ipady=5)

        # Clear All Button
        self.clear_button = tk.Button(
            self.action_frame, text="Clear All", font=("Helvetica", 10, "bold"),
            bg="#555555", fg="white", bd=0, width=16, cursor="hand2",
            activebackground="#333333", activeforeground="white",
            command=self.clear_all
        )
        self.clear_button.grid(row=0, column=1, padx=10, ipady=5)

    # --- FUNCTIONALITY ---
    def add_task(self):
        task = self.task_entry.get().strip()
        if task != "":
            self.task_listbox.insert(tk.END, f" ✓  {task}")
            self.task_entry.delete(0, tk.END)  # Clear entry field
        else:
            messagebox.showwarning("Warning", "You cannot add an empty task!")

    def delete_task(self):
        try:
            # Get index of selected item
            selected_task_index = self.task_listbox.curselection()[0]
            self.task_listbox.delete(selected_task_index)
        except IndexError:
            messagebox.showwarning("Warning", "Please select a task to delete.")

    def clear_all(self):
        if messagebox.askyesno("Confirm", "Are you sure you want to delete all tasks?"):
            self.task_listbox.delete(0, tk.END)

# Run the Application
if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()