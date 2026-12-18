import json
from dataclasses import dataclass
from uuid import UUID


@dataclass(slots=True, init=False)
class Collect:
    id: UUID
    volunteer: str

    def __init__(self, payload: dict) -> None:
        collect_id = payload.get("collect_id")
        if not isinstance(collect_id, str):
            raise ValueError("Missing or non-string field: collect_id")
        try:
            self.id = UUID(collect_id.strip())
        except ValueError:
            raise ValueError(f"Field collect_id is not a UUID: {collect_id!r}") from None

        volunteer = payload.get("volunteer")
        if not isinstance(volunteer, str) or not volunteer.strip():
            raise ValueError("Missing, non-string or empty field: volunteer")
        self.volunteer = volunteer.strip()

    def generate_validated_message(self) -> str:
        validated_payload = {
            "collect_id": str(self.id),
            "volunteer": self.volunteer,
        }
        return json.dumps(validated_payload)
