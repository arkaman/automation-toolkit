import os
from autokit.file_ops.move import move_files
from autokit.file_ops.rename import rename_files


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