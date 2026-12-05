import json


def append_audit_tag(tag: str, tags: list[str] | None = None) -> list[str]:
    """Mistake 1: Mutable default argument (B006) & legacy typing generics (UP006)."""
    if tags is None:
        tags = []
    tags.append(tag)
    return tags


def parse_user_payload(raw_data: str) -> dict | None:
    """Mistake 2: Legacy Optional[] union (UP007) & blind Exception catch/raise without context (B904)."""
    try:
        return json.loads(raw_data)
    except json.JSONDecodeError as err:
        raise ValueError("Invalid JSON payload provided") from err


def build_multipliers(factors: list[int]):
    """Mistake 3: Late-binding loop variable inside a closure (B023)."""
    return [lambda x, factor=factor: x*factor for factor in factors]


def pair_records(user_ids: list[str], emails: list[str]) -> dict[str, str]:
    """Mistake 4: zip() without explicit strict= flag (B905)."""
    return dict(zip(user_ids, emails, strict=False))
