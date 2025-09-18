# 📂 Batch File Renamer (Python)

A simple Python command-line program to **batch rename files** inside a folder.  
You can choose the **file type** (e.g., `.CSV`, `.JPG`, `.TXT`) and apply different **renaming formats** like prefix, suffix, or sequential numbering.

---

## 🚀 Features
- Select a folder containing files to rename.
- Filter files by type (`CSV`, `JPG`, `TXT`).
- Rename files using one of the following formats:
  - **Prefix** → `project-1.txt`, `project-2.txt`
  - **Suffix** → `1-project.txt`, `2-project.txt`
  - **Sequential numbering** → `100-project.txt`, `200-project.txt`
- User confirmation before renaming.
- Safe renaming (skips if a file with the new name already exists).
- Simple text-based menu.

---

## 🛠️ How It Works
1. Run the program.
2. Choose an option from the menu:
   - `1` → Provide a folder path and rename files.
   - `2` → Exit the program.
3. Select:
   - The **file type** (CSV, JPG, TXT).
   - The **renaming format** (prefix, suffix, sequential numbering).
4. Provide a **new base name** for the files.
5. Preview and confirm renaming.
6. Files get renamed successfully.

---

## 📋 Example

**Before:**
