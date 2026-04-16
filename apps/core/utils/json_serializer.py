from decimal import Decimal


def convert_to_json_serializable(obj):
    if isinstance(obj, dict):
        return {k: convert_to_json_serializable(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [convert_to_json_serializable(x) for x in obj]
    elif isinstance(obj, tuple):
        return [convert_to_json_serializable(x) for x in obj]  # convert tuple → list
    elif isinstance(obj, Decimal):
        return float(obj)  # or str(obj) if you prefer
    else:
        return obj
