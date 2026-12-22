def validate_output(output):

    # Check whether output is empty
    if output is None:
        return False, "Output cannot be empty"

    # Check output format
    if not isinstance(output, dict):
        return False, "Output must be a dictionary"

    # Check missing values
    if not output:
        return False, "Output dictionary is empty"

    for key, value in output.items():

        if value is None:
            return False, f"{key} cannot be empty"

        if isinstance(value, str) and not value.strip():
            return False, f"{key} cannot be empty"

    return True, "Output is valid"


# Test the function
sample_output = {
    "product": "Laptop",
    "price": 50000,
    "availability": "Available"
}

result = validate_output(sample_output)

print(result)