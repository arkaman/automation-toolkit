# 🧰 Automation Toolkit

A small collection of command-line tools for everyday automation tasks.

This project is designed to grow over time with new utilities for file operations, scripting, and general productivity.

---

## Features

* Move files by extension
* Batch rename files
* Generate random passwords
* Merge multiple PDFs
* More tools coming soon...

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/arkaman/automation-toolkit.git
cd automation-toolkit
```

### 2. (Optional but recommended) Create a virtual environment

```bash
python -m venv venv
```

#### Activate the environment:

* **Linux/macOS:**

```bash
source venv/bin/activate
```

* **Windows:**

```cmd
venv\Scripts\activate
```

### 3. Install the toolkit

```bash
pip install -e .
```

### 4. Using `autokit` globally

After installation, the `autokit` command will be available in your terminal.
If it’s not recognized, it likely means your Python scripts directory is not in your system `PATH`.

#### Check where it was installed:

```bash
which autokit
```

#### Add it to PATH (if needed)

* **Linux/macOS:**

```bash
export PATH="$HOME/.local/bin:$PATH"
```

To make it permanent, add it to your shell config (~/.bashrc, ~/.zshrc):

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
```

* **Windows:**
1. Search Environment Variables
2. Edit Path
3. Add your Python Scripts directory (e.g. PythonXX/Scripts)

#### Verify installation

```bash
autokit --help
```

---

## Usage

```bash
# Move files by extension
autokit move <source> <extensions> <target>

# Rename files in batch
autokit rename <folder> <base_name>

# Merge PDFs
autokit mergepdf output file1.pdf file2.pdf file3.pdf

# Merge all PDFs in a folder
autokit mergepdffolder ./docs output

# Generate a password
autokit password --length 16
```

---

## Project Structure

```
src/
  autokit/
    cli.py
    file_ops/
    utils/
```

---

## Tech

* Python
* Typer (for CLI)
* Rich (progress bars & UI)
* pypdf (PDF processing)

---

## Testing

```bash
pytest
```

---

## License

MIT
