import typer
from typing import List
from autokit.file_ops.move import move_files
from autokit.file_ops.rename import rename_files
from autokit.file_ops.pdf_merge import merge_pdfs_folder, merge_pdfs
from autokit.utils.password import generate_password

app = typer.Typer()

@app.command()
def move(source: str, extensions: str, target: str):
    """Move files by extension"""
    ext_list = extensions.split(",")
    move_files(source, ext_list, target)

@app.command()
def rename(folder: str, base_name: str):
    """Rename files in batch"""
    rename_files(folder, base_name)

@app.command()
def password(length: int = 12):
    """Generate a random password"""
    print(generate_password(length))

@app.command()
def mergepdf(output: str, inputs: List[str] = typer.Argument(...)):
    """Merge multiple PDFs into one"""
    if not inputs:
        print("Please provide input PDF files.")
        return
    merge_pdfs(inputs, output)

@app.command()
def mergepdffolder(folder: str, output: str):
    """Merge all PDFs in a folder"""
    merge_pdfs_folder(folder, output)

if __name__ == "__main__":
    app()