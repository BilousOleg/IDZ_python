import asyncio
import pytest
from recursive_search import recursive_search

@pytest.mark.asyncio
async def test_recursive_search_finds_files_by_extension(tmp_path):
  root = tmp_path / "search_dir"
  root.mkdir()

  subdir = root / "subfolder"
  subdir.mkdir()

  file1 = root / "document.txt"
  file2 = root / "notes.txt"
  file3 = subdir / "data.txt"
  file4 = subdir / "script.py"

  file1.write_text("Document content")
  file2.write_text("Notes content")
  file3.write_text("Data content")
  file4.write_text("Python script")

  stop_event = asyncio.Event()
  results = []

  await recursive_search(
    str(root),
    ".txt",
    stop_event,
    results
  )

  expected = {
    str(file1),
    str(file2),
    str(file3)
  }

  assert set(results) == expected
  assert len(results) == 3

@pytest.mark.asyncio
async def test_recursive_search_stops_on_stop_event_set(tmp_path):
  root = tmp_path / "search_dir"
  root.mkdir()

  for i in range(20):
    file = root / f"file{i + 1}.txt"
    file.write_text(f"File{i + 1} content")

  stop_event = asyncio.Event()
  results = []

  stop_event.set()

  await recursive_search(
    str(root),
    ".txt",
    stop_event,
    results
  )

  assert len(results) == 0