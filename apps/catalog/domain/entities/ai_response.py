from dataclasses import dataclass, field
from typing import Any, Dict, Optional, Generic, TypeVar

T = TypeVar("T")


@dataclass
class AIResponse(Generic[T]):
    success: bool
    data: Optional[T] = None
    error: Optional[Dict[str, Any]] = None
    meta: Optional[Dict[str, Any]] = field(default_factory=dict)

    @classmethod
    def from_json(
        cls, json_data: Dict[str, Any], data_mapper_func=None
    ) -> "AIResponse":
        """
        Converts a raw JSON dict into this Entity.
        Optional: Pass a data_mapper_func if 'data' needs to be a specific Class.
        """
        success = json_data.get("success", False)
        raw_data = json_data.get("data")
        error = json_data.get("error")
        meta = json_data.get("meta", {})

        # If we have a mapper for the internal data (like a SearchIntent class)
        # and the call was successful, use it.
        if success and data_mapper_func and raw_data:
            data = data_mapper_func(raw_data)
        else:
            data = raw_data

        return cls(success=success, data=data, error=error, meta=meta)
