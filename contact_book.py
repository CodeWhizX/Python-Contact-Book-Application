
import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
import re

FILE_NAME = "contacts.json"


class ContactBook:
    def __init__(self, root):
        self.root = root
        self.root.title("Contact Book App")
        self.root.geometry("950x600")
        self.root.minsize(800, 500)

        self.contacts = []
        self.selected_contact = None

        self.load_contacts()
        self.create_widgets()
        self.display_contacts()

    def load_contacts(self):
        if os.path.exists(FILE_NAME):
            try:
                with open(FILE_NAME, "r", encoding="utf-8") as file:
                    self.contacts = json.load(file)
            except (json.JSONDecodeError, OSError):
                messagebox.showerror(
                    "Error", "Could not read contacts.json"
                )
                self.contacts = []

    def save_contacts(self):
        try:
            with open(FILE_NAME, "w", encoding="utf-8") as file:
                json.dump(
                    self.contacts, file,
                    indent=4, ensure_ascii=False
                )
        except OSError as error:
            messagebox.showerror("Save Error", str(error))

    def create_widgets(self):
        title = tk.Label(
            self.root,
            text="CONTACT BOOK",
            font=("Arial", 22, "bold")
        )
        title.pack(pady=15)

        main = tk.Frame(self.root)
        main.pack(fill="both", expand=True, padx=20, pady=10)

        # Contact form
        form = tk.LabelFrame(
            main, text="Contact Details",
            font=("Arial", 12, "bold"), padx=15, pady=15
        )
        form.pack(side="left", fill="y", padx=(0, 15))

        self.name_var = tk.StringVar()
        self.phone_var = tk.StringVar()
        self.email_var = tk.StringVar()

        fields = [
            ("Name", self.name_var),
            ("Phone", self.phone_var),
            ("Email", self.email_var)
        ]

        for label, variable in fields:
            tk.Label(form, text=label).pack(anchor="w", pady=(8, 2))
            tk.Entry(
                form, textvariable=variable, width=28
            ).pack()

        tk.Label(form, text="Address").pack(
            anchor="w", pady=(8, 2)
        )

        self.address_text = tk.Text(form, width=28, height=5)
        self.address_text.pack()

        tk.Button(
            form, text="Add Contact",
            width=22, command=self.add_contact
        ).pack(pady=(15, 5))

        tk.Button(
            form, text="Update Contact",
            width=22, command=self.update_contact
        ).pack(pady=5)

        tk.Button(
            form, text="Delete Contact",
            width=22, command=self.delete_contact
        ).pack(pady=5)

        tk.Button(
            form, text="Clear Fields",
            width=22, command=self.clear_fields
        ).pack(pady=5)

        # Contact list and search
        right = tk.Frame(main)
        right.pack(side="right", fill="both", expand=True)

        search_frame = tk.Frame(right)
        search_frame.pack(fill="x", pady=(0, 10))

        self.search_var = tk.StringVar()

        tk.Label(search_frame, text="Search:").pack(side="left")

        search_entry = tk.Entry(
            search_frame, textvariable=self.search_var
        )
        search_entry.pack(side="left", fill="x", expand=True, padx=8)
        search_entry.bind(
            "<KeyRelease>", lambda event: self.display_contacts()
        )

        tk.Button(
            search_frame, text="Clear Search",
            command=self.clear_search
        ).pack(side="right")

        columns = ("Name", "Phone", "Email")

        self.tree = ttk.Treeview(
            right, columns=columns, show="headings"
        )

        for column in columns:
            self.tree.heading(column, text=column)
            self.tree.column(column, width=150)

        self.tree.pack(fill="both", expand=True)
        self.tree.bind(
            "<<TreeviewSelect>>", self.select_contact
        )

        self.count_label = tk.Label(right, text="Total Contacts: 0")
        self.count_label.pack(anchor="w", pady=8)

    def validate_contact(self):
        name = self.name_var.get().strip()
        phone = self.phone_var.get().strip()
        email = self.email_var.get().strip()

        if not name:
            messagebox.showwarning("Validation", "Name is required.")
            return None

        if not re.fullmatch(r"[0-9+()\-\s]{7,20}", phone):
            messagebox.showwarning(
                "Validation", "Enter a valid phone number."
            )
            return None

        if email and not re.fullmatch(
            r"[^@\s]+@[^@\s]+\.[^@\s]+", email
        ):
            messagebox.showwarning(
                "Validation", "Enter a valid email address."
            )
            return None

        return {
            "name": name,
            "phone": phone,
            "email": email,
            "address": self.address_text.get(
                "1.0", tk.END
            ).strip()
        }

    def add_contact(self):
        contact = self.validate_contact()
        if contact is None:
            return

        self.contacts.append(contact)
        self.save_contacts()
        self.display_contacts()
        self.clear_fields()
        messagebox.showinfo("Success", "Contact added successfully!")

    def update_contact(self):
        if self.selected_contact is None:
            messagebox.showwarning(
                "Select Contact", "Select a contact first."
            )
            return

        contact = self.validate_contact()
        if contact is None:
            return

        index = self.selected_contact
        self.contacts[index] = contact

        self.save_contacts()
        self.display_contacts()
        self.clear_fields()
        messagebox.showinfo("Success", "Contact updated!")

    def delete_contact(self):
        if self.selected_contact is None:
            messagebox.showwarning(
                "Select Contact", "Select a contact first."
            )
            return

        if messagebox.askyesno(
            "Confirm Delete", "Delete this contact?"
        ):
            del self.contacts[self.selected_contact]
            self.save_contacts()
            self.display_contacts()
            self.clear_fields()

    def display_contacts(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        query = self.search_var.get().strip().lower()

        sorted_contacts = sorted(
            enumerate(self.contacts),
            key=lambda item: item[1]["name"].lower()
        )

        for index, contact in sorted_contacts:
            if (
                query in contact["name"].lower()
                or query in contact["phone"].lower()
            ):
                self.tree.insert(
                    "", "end",
                    iid=str(index),
                    values=(
                        contact["name"],
                        contact["phone"],
                        contact["email"]
                    )
                )

        self.count_label.config(
            text=f"Total Contacts: {len(self.contacts)}"
        )

    def select_contact(self, event=None):
        selected = self.tree.selection()

        if not selected:
            return

        self.selected_contact = int(selected[0])
        contact = self.contacts[self.selected_contact]

        self.name_var.set(contact["name"])
        self.phone_var.set(contact["phone"])
        self.email_var.set(contact["email"])

        self.address_text.delete("1.0", tk.END)
        self.address_text.insert("1.0", contact["address"])

    def clear_fields(self):
        self.name_var.set("")
        self.phone_var.set("")
        self.email_var.set("")
        self.address_text.delete("1.0", tk.END)
        self.selected_contact = None

        for item in self.tree.selection():
            self.tree.selection_remove(item)

    def clear_search(self):
        self.search_var.set("")
        self.display_contacts()


if __name__ == "__main__":
    root = tk.Tk()
    app = ContactBook(root)
    root.mainloop()
