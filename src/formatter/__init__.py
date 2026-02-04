import math
from typing import Final

SIZE_NAME: Final[list[str]] = ["B", "KB", "MB", "GB", "TB"]


class NegativeSizeBytesError(ValueError):
    """Custom error that is raised size bytes is negative."""

    def __init__(self, size_bytes: int, message: str) -> None:
        self.size_bytes = size_bytes
        super().__init__(message)


def format_file_size(size_bytes: int) -> str:
    """
    Converts sizes into human-readable formats such asKilobytes, Megabytes,
    or Gigabytes.

    size_bytes
        An integer representing the file size in bytes.

    Raises a ValueError if size_bytes is negative.
    """
    if size_bytes < 0:
        raise NegativeSizeBytesError(
            size_bytes=size_bytes, message="Size cannot be negative"
        )
    elif size_bytes == 0:
        return f"{size_bytes} {SIZE_NAME[0]}"

    i = math.floor(math.log(size_bytes) / math.log(1024))
    p = math.pow(1024, i)
    s = size_bytes / p

    return f"{s:.2f} {SIZE_NAME[i]}"
