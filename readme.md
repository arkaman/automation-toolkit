# 🧰 Automation Toolkit

A small collection of command-line tools for everyday automation tasks.

This project is designed to grow over time with new utilities for file operations, scripting, and general productivity.

---

## Features

* Move files by extension
* Batch rename files
* Generate random passwords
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

---

## Usage

```bash
# Move files by extension
autokit move <source> <extensions> <target>

# Rename files in batch
autokit rename <folder> <base_name>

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

---

## Testing

```bash
pytest
```

---

## License

MIT