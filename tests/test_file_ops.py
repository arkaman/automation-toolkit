import os
from pypdf import PdfWriter, PdfReader
from pathlib import Path
from autokit.file_ops.move import move_files
from autokit.file_ops.rename import rename_files
from autokit.file_ops.pdf_merge import merge_pdfs, merge_pdfs_folder


# Test cases for move_files
def test_move_files_moves_only_matching_extensions(tmp_path):
    source = tmp_path / "source"
    target = tmp_path / "target"

    source.mkdir()
    target.mkdir()

    # Create files
    txt_file = source / "file1.txt"
    jpg_file = source / "file2.jpg"
    txt_file.write_text("hello")
    jpg_file.write_text("image")

    move_files(str(source), [".txt"], str(target))

    # txt should be moved
    assert not txt_file.exists()
    assert (target / "file1.txt").exists()

    # jpg should remain
    assert jpg_file.exists()


def test_move_files_skips_existing_files(tmp_path):
    source = tmp_path / "source"
    target = tmp_path / "target"

    source.mkdir()
    target.mkdir()

    file1 = source / "file.txt"
    file1.write_text("data")

    # Same file already exists in target
    existing = target / "file.txt"
    existing.write_text("existing")

    move_files(str(source), [".txt"], str(target))

    # Original should still exist (skipped)
    assert file1.exists()
    assert existing.exists()


# Test cases for rename_files
def test_rename_files_basic(tmp_path):
    folder = tmp_path / "files"
    folder.mkdir()

    (folder / "a.txt").write_text("1")
    (folder / "b.txt").write_text("2")

    rename_files(str(folder), "test")

    files = sorted(os.listdir(folder))

    assert "test_1.txt" in files
    assert "test_2.txt" in files


def test_rename_files_skips_directories(tmp_path):
    folder = tmp_path / "files"
    folder.mkdir()

    (folder / "a.txt").write_text("1")
    (folder / "subfolder").mkdir()

    rename_files(str(folder), "test")

    files = os.listdir(folder)

    # Directory should still exist
    assert "subfolder" in files


def test_rename_files_empty_folder(tmp_path):
    folder = tmp_path / "empty"
    folder.mkdir()

    rename_files(str(folder), "test")

    assert os.listdir(folder) == []


# create dummy PDFs
def create_dummy_pdf(path: Path, num_pages: int = 1):
    writer = PdfWriter()
    for _ in range(num_pages):
        writer.add_blank_page(width=72, height=72)

    with open(path, "wb") as f:
        writer.write(f)


# Test cases for merge_pdfs
def test_merge_pdfs_basic(tmp_path):
    file1 = tmp_path / "a.pdf"
    file2 = tmp_path / "b.pdf"
    output = tmp_path / "out.pdf"

    create_dummy_pdf(file1, 2)
    create_dummy_pdf(file2, 3)

    merge_pdfs([str(file1), str(file2)], str(output))

    assert output.exists()

    reader = PdfReader(output)
    assert len(reader.pages) == 5  # 2 + 3


def test_merge_pdfs_skips_non_pdf(tmp_path):
    file1 = tmp_path / "a.pdf"
    file2 = tmp_path / "b.txt"
    output = tmp_path / "out.pdf"

    create_dummy_pdf(file1, 1)
    file2.write_text("not a pdf")

    merge_pdfs([str(file1), str(file2)], str(output))

    reader = PdfReader(output)
    assert len(reader.pages) == 1


def test_merge_pdfs_no_valid_files(tmp_path):
    file1 = tmp_path / "a.txt"
    file1.write_text("hello")

    output = tmp_path / "out.pdf"

    merge_pdfs([str(file1)], str(output))

    assert not output.exists()


def test_merge_pdfs_auto_extension(tmp_path):
    file1 = tmp_path / "a.pdf"
    create_dummy_pdf(file1)

    output = tmp_path / "out"  # no extension

    merge_pdfs([str(file1)], str(output))

    assert (tmp_path / "out.pdf").exists()


# Test cases for merge_pdfs_folder
def test_merge_pdfs_folder_basic(tmp_path):
    folder = tmp_path / "pdfs"
    folder.mkdir()

    create_dummy_pdf(folder / "a.pdf", 1)
    create_dummy_pdf(folder / "b.pdf", 2)

    output = tmp_path / "merged.pdf"

    merge_pdfs_folder(str(folder), str(output))

    assert output.exists()

    reader = PdfReader(output)
    assert len(reader.pages) == 3


def test_merge_pdfs_folder_ignores_non_pdfs(tmp_path):
    folder = tmp_path / "pdfs"
    folder.mkdir()

    create_dummy_pdf(folder / "a.pdf", 1)
    (folder / "b.txt").write_text("hello")

    output = tmp_path / "merged.pdf"

    merge_pdfs_folder(str(folder), str(output))

    reader = PdfReader(output)
    assert len(reader.pages) == 1


def test_merge_pdfs_folder_empty(tmp_path):
    folder = tmp_path / "empty"
    folder.mkdir()

    output = tmp_path / "merged.pdf"

    merge_pdfs_folder(str(folder), str(output))

    assert not output.exists()


def test_merge_pdfs_folder_invalid_path(tmp_path):
    output = tmp_path / "merged.pdf"

    merge_pdfs_folder("non_existent_folder", str(output))

    assert not output.exists()