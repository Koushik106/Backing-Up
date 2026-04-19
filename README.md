# 📂 Simple File Backup Script

## 📌 Overview

This is a lightweight Python script that backs up files from a source directory to a backup directory. It checks for existing files in the backup location and only updates them if the source file has been modified more recently.

---

## ⚙️ How It Works

* Prompts the user to enter:

  * Source folder path
  * Backup folder path
* Iterates through all files in the source folder
* For each file:

  * If it **does not exist** in the backup → it is copied
  * If it **exists**, it compares modification times:

    * If the source file is newer → it updates the backup

---

## 🚀 Features

* Simple and easy to use
* Prevents unnecessary copying
* Preserves file metadata using `shutil.copy2()`
* Provides console output for actions performed

---

## ⚠️ Limitations

* ❌ **Does NOT back up folders or subfolders**
* ❌ Only processes files in the **top-level directory**
* ❌ No error handling for invalid paths (yet)
* ❌ No scheduling or automation (manual run only)

---

## 🧪 Usage

1. Run the script:

   ```bash
   python backup.py
   ```

2. Enter paths when prompted:

   ```
   Enter source folder path: /path/to/source
   Enter backup folder path: /path/to/backup
   ```

---

## 📁 Example Output

```
file1.txt updated in backup !
Things Backedup !!
```

---

## 🛠️ Future Improvements

* Add support for subfolders (recursive backup)
* Add error handling (invalid paths, permissions)
* Add logging instead of print statements
* Add scheduled/automatic backups

---

## 📄 License

MIT License
