def validate_input(data):

    if not isinstance(data, dict):
        return False, "Input must be a dictionary"

    if not data:
        return False, "Input cannot be empty"

    for key, value in data.items():

        if value is None:
            return False, f"{key} cannot be empty"

        if isinstance(value, str) and not value.strip():
            return False, f"{key} cannot be empty"

    return True, "Input is valid"


# Test the function
sample = {
    "product": "Laptop",
    "price": 50000,
    "quality": "High"
}

result = validate_input(sample)

print(result)