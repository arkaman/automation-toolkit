import typer
from autokit.file_ops.move import move_files
from autokit.file_ops.rename import rename_files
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

if __name__ == "__main__":
    app()