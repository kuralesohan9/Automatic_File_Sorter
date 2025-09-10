# Automatic File Sorter 📂

A simple Python script that automatically organizes files into separate folders based on their file extensions (CSV, TXT, PNG/JPEG, etc.).  
This helps keep your workspace clean and structured.

---

## ✨ Features

- Automatically detects and moves files into categorized folders.
- Supports **CSV, TXT, PNG, JPEG, JPG** files by default.
- Creates folders if they don’t exist.
- Easily extendable for more file types.
- Works on **Windows, Linux, and macOS**.

---

## 🛠️ Tech Stack

- **Python 3.x**
- `os` module → for handling directories and paths.
- `shutil` module → for moving files.

---

## 📂 Project Structure

## 📂 Project Structure

```text
Automatic_file_sorting/
│── sorted_files/               # Destination folder (auto-created)
│   ├── csv files/
│   ├── text documents/
│   ├── png images/
│
│── analysis.jpeg                # Example image file
│── processes_analytics.jpg      # Example image file
│── Salary_Data.csv              # Example CSV file
│── Salary.txt                   # Example text file
│── sorting_script.py            # Main Python script
│── README.md                    # Documentation

```
