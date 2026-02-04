from formatter import format_file_size


def test_format_file_size_returns_GB_format() -> None:
    assert format_file_size(1024**3) == "1.00 GB"
