from formatter import format_file_size


class TestFormatFileSize:
    def test_format_file_size_returns_format_zero(self) -> None:
        assert format_file_size(0) == "0 B"

    def test_format_file_size_returns_format_one_byte(self) -> None:
        assert format_file_size(1) == "1.00 B"

    def test_format_file_size_returns_format_kb(self) -> None:
        assert format_file_size(1024) == "1.00 KB"

    def test_format_file_size_returns_format_mb(self) -> None:
        assert format_file_size(1024**2) == "1.00 MB"

    def test_format_file_size_returns_format_gb(self) -> None:
        assert format_file_size(1024**3) == "1.00 GB"

    def test_format_file_size_returns_format_tb(self) -> None:
        assert format_file_size(1024**4) == "1.00 TB"
