"""Domain validation examples."""
from dataclasses import dataclass


class ValidationError(ValueError):
    """Raised when input violates a domain invariant."""


@dataclass(frozen=True, slots=True)
class TextRecord:
    record_id: str
    text: str

    def __post_init__(self) -> None:
        if not self.record_id.strip():
            raise ValidationError("record_id cannot be blank")
        if not self.text.strip():
            raise ValidationError("text cannot be blank")
