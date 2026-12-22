def safety_check(data):

    # Check whether data exists
    if data is None:
        return False, "Data is missing"

    # Check data format
    if not isinstance(data, dict):
        return False, "Invalid data format"

    # Check empty data
    if not data:
        return False, "Data cannot be empty"

    # Check each field
    for key, value in data.items():

        if value is None:
            return False, f"{key} cannot be empty"

        if isinstance(value, str):

            if len(value) > 1000:
                return False, f"{key} is too long"

    return True, "Safety check passed"


# Test the function
sample_data = {
    "product": "Laptop",
    "category": "Electronics",
    "description": "High performance laptop"
}

result = safety_check(sample_data)

print(result)