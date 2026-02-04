from dataclasses import dataclass, field

import pytest

from formatter import format_file_size


@dataclass
class FileSizeTestCase:
    size_bytes: int
    expected_format: str
    id: str = field(init=False)

    def __post_init__(self) -> None:
        self.id = f"test_format_file_size_{self.size_bytes}_bytes"


class TestFormatFileSize:
    @pytest.mark.parametrize(
        "test_case",
        [
            FileSizeTestCase(0, "0 B"),
            FileSizeTestCase(1, "1.00 B"),
            FileSizeTestCase(1024, "1.00 KB"),
            FileSizeTestCase(1024**2, "1.00 MB"),
            FileSizeTestCase(1024**3, "1.00 GB"),
            FileSizeTestCase(1024**4, "1.00 TB"),
        ],
        ids=lambda test_case: test_case.id,
    )
    def test_format_file_size_returns_format_zero(
        self, test_case: FileSizeTestCase
    ) -> None:
        assert format_file_size(test_case.size_bytes) == test_case.expected_format

    def test_format_file_size_negative_size(self) -> None:
        with pytest.raises(ValueError, match=r"(?i)^size cannot be negative$"):
            format_file_size(-1)
