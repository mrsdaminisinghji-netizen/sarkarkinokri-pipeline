
import json
from pathlib import Path
from jsonschema import validate, ValidationError

# ----------------------------
# CONFIG / PATHS
# ----------------------------
BASE_PATH = Path("/content/drive/MyDrive/sarkarkinokri-pipeline")
SCHEMAS_PATH = BASE_PATH / "schemas"

# ----------------------------
# VALIDATOR ENGINE
# ----------------------------
def validate_json_data(data: dict, schema_name: str) -> bool:
    """Validates a JSON data object against a specified schema."""
    schema_file = SCHEMAS_PATH / f"{schema_name}.json"
    if not schema_file.exists():
        print(f"Error: Schema file not found: {schema_file}")
        return False

    with open(schema_file, "r") as f:
        schema = json.load(f)

    try:
        validate(instance=data, schema=schema)
        print(f"Data validated successfully against {schema_name}.json")
        return True
    except ValidationError as e:
        print(f"Validation Error against {schema_name}.json: {e.message}")
        return False
    except Exception as e:
        print(f"An unexpected error occurred during validation: {e}")
        return False

# ----------------------------
# TEST / RUN
# ----------------------------
if __name__ == "__main__":
    # Example Schema (save this to schemas/test_schema.json)
    test_schema_content = {
        "type": "object",
        "properties": {
            "name": {"type": "string"},
            "age": {"type": "integer", "minimum": 0}
        },
        "required": ["name"]
    }
    schema_dir = SCHEMAS_PATH
    schema_dir.mkdir(parents=True, exist_ok=True)
    with open(schema_dir / "test_schema.json", "w") as f:
        json.dump(test_schema_content, f, indent=2)

    # Example Valid Data
    valid_data = {"name": "Alice", "age": 30}
    print("
Validating valid_data:")
    validate_json_data(valid_data, "test_schema")

    # Example Invalid Data
    invalid_data = {"age": -5}
    print("
Validating invalid_data:")
    validate_json_data(invalid_data, "test_schema")
