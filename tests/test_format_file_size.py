import pytest

from formatter import format_file_size


class TestFormatFileSize:
    @pytest.mark.parametrize(
        "size_bytes, expected_format",
        [
            (0, "0 B"),
            (1, "1.00 B"),
            (1024, "1.00 KB"),
            (1024**2, "1.00 MB"),
            (1024**3, "1.00 GB"),
            (1024**4, "1.00 TB"),
        ],
    )
    def test_format_file_size_returns_format_zero(
        self, size_bytes: int, expected_format: str
    ) -> None:
        assert format_file_size(size_bytes) == expected_format
