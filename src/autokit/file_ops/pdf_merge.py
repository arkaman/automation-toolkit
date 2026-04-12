from pypdf import PdfReader, PdfWriter
import os
import typer
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn, TimeRemainingColumn

def merge_pdfs(input_files, output_file):
    # Ensure .pdf extension
    if not output_file.lower().endswith(".pdf"):
        output_file += ".pdf"

    # Validate inputs
    valid_files = []
    for file in input_files:
        if not os.path.exists(file):
            typer.echo(f"Skipping missing file: {file}")
            continue

        if not file.lower().endswith(".pdf"):
            typer.echo(f"Skipping non-PDF file: {file}")
            continue

        valid_files.append(file)

    if not valid_files:
        typer.echo("No valid PDF files to merge.")
        return

    # Overwrite confirmation
    if os.path.exists(output_file):
        if not typer.confirm(f"{output_file} already exists. Overwrite?"):
            typer.echo("Aborted.")
            return

    writer = PdfWriter()

    # Create progress bar
    with Progress(
        SpinnerColumn(),
        TextColumn("[bold blue]{task.description}"),
        BarColumn(),
        TextColumn("{task.completed}/{task.total} files"),
        TimeRemainingColumn(),
    ) as progress:

        task = progress.add_task("Merging PDFs...", total=len(valid_files))

        for file in valid_files:
            reader = PdfReader(file)

            for page in reader.pages:
                writer.add_page(page)

            progress.advance(task)

    with open(output_file, "wb") as f:
        writer.write(f)

    typer.echo(f"\nMerged PDF saved as: {output_file}")

from pathlib import Path
import typer


def merge_pdfs_folder(folder, output_file):
    folder_path = Path(folder)

    # Validate folder
    if not folder_path.exists() or not folder_path.is_dir():
        typer.echo(f"Invalid folder: {folder}")
        return

    # Ensure .pdf extension for output
    if not output_file.lower().endswith(".pdf"):
        output_file += ".pdf"

    # Collect PDF files strictly
    files = sorted([
        str(f)
        for f in folder_path.iterdir()
        if f.is_file() and f.suffix.lower() == ".pdf"
    ])

    if not files:
        typer.echo("No PDF files found in the folder.")
        return

    typer.echo(f"Found {len(files)} PDF(s) in '{folder}'")

    # Overwrite confirmation
    if Path(output_file).exists():
        if not typer.confirm(f"{output_file} already exists. Overwrite?"):
            typer.echo("Aborted.")
            return

    # Delegate to main function
    merge_pdfs(files, output_file)