# Contact Book App

A beginner-friendly desktop Contact Book application developed using **Python and Tkinter**. It allows users to manage personal contacts through a simple graphical user interface with CRUD functionality.

## Features

- **Add Contacts:** Save names, phone numbers, email addresses, and physical addresses.
- **View Contacts:** Display all saved contacts in a structured table.
- **Update Contacts:** Edit existing contact information.
- **Delete Contacts:** Remove unwanted contact entries.
- **Search Contacts:** Find contacts by name or phone number.
- **Alphabetical Sorting:** Automatically organize contacts by name.
- **Data Persistence:** Store contact information in a JSON file.
- **Input Validation:** Validate names, phone numbers, and email addresses.

## Technologies Used

- Python 3
- Tkinter (GUI)
- JSON (Data Storage)
- Regular Expressions (Input Validation)

## Project Structure

```text
Contact-Book-App/
├── contact_book.py
├── contacts.json
├── README.md
└── venv/
```

> `contacts.json` is created automatically when the first contact is saved. Do not upload your virtual environment or personal contact data to GitHub.

## Installation and Setup

### 1. Clone the Repository

Replace `YOUR-USERNAME` with your GitHub username.

```bash
git clone https://github.com/YOUR-USERNAME/Contact-Book-App.git
```

### 2. Navigate to the Project Directory

```bash
cd Contact-Book-App
```

### 3. Create a Virtual Environment

```bash
python3 -m venv venv
```

### 4. Activate the Virtual Environment

On Linux:

```bash
source venv/bin/activate
```

### 5. Install Tkinter if Needed

On Linux Mint or Ubuntu:

```bash
sudo apt install python3-tk python3-venv
```

### 6. Run the Application

```bash
python contact_book.py
```

## How to Use

1. Launch the application.
2. Enter the contact's name, phone number, email, and address.
3. Click **Add Contact** to save the information.
4. Select a contact from the table to load its details into the form.
5. Use **Update Contact** to modify the selected contact.
6. Use **Delete Contact** to remove the selected contact.
7. Enter a name or phone number in the search field to find a contact.
8. Click **Clear Fields** to reset the form.

## Data Storage

The application uses a JSON file (`contacts.json`) to store contact information.

Example:

```json
[
    {
        "name": "John",
        "phone": "9876543210",
        "email": "john@example.com",
        "address": "Bangalore, Karnataka"
    }
]
```

## Security Note

Contact details are stored as plain text in the JSON file. This project is intended for learning purposes and does not currently provide encryption. Avoid storing real or sensitive personal contact information in this version.

## Learning Outcomes

- Python object-oriented programming.
- Desktop GUI development using Tkinter.
- Create, Read, Update, and Delete (CRUD) operations.
- JSON file handling and data persistence.
- Input validation using regular expressions.
- Searching, sorting, and GUI event handling.

## Future Improvements

- Duplicate-contact detection.
- Import and export contacts.
- Contact profile pictures.
- SQLite database integration.
- Password protection and encrypted storage.
- Improved graphical interface.

## Author

**Md Rizwan**

## License

This project is available for educational and learning purposes. Add an MIT License file if you intend to distribute it under the MIT License.
