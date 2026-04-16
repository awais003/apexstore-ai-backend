class Entity:
    def to_dict(self):
        result = {}

        for key, value in self.__dict__.items():
            if isinstance(value, Entity):
                result[key] = value.to_dict()

            elif isinstance(value, list):
                result[key] = [
                    item.to_dict() if isinstance(item, Entity) else item
                    for item in value
                ]

            else:
                result[key] = value

        return result

    def map_from(self, command: any, exclude: list[str] = None):  # type: ignore
        """
        Dynamically maps attributes from a Command DTO to the Entity.
        """
        exclude = exclude or []
        # Get all fields from the Command dataclass
        for key, value in command.__dict__.items():
            if key not in exclude and hasattr(self, key):
                setattr(self, key, value)
