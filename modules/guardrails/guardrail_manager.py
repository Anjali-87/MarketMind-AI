from .input_validator import validate_input
from .output_validator import validate_output
from .business_rules import check_business_rules
from .safety_checks import safety_check
from .permission_check import check_permission


class GuardrailManager:

    # Validate user input
    def check_input(self, data):

        valid, message = validate_input(data)

        if not valid:
            return False, message

        valid, message = safety_check(data)

        if not valid:
            return False, message

        return True, "Input approved"

    # Check product business rules
    def check_product(self, product):

        valid, message = check_business_rules(product)

        if not valid:
            return False, message

        return True, "Product approved"

    # Validate application output
    def check_output(self, output):

        return validate_output(output)

    # Check user permissions
    def check_user_permission(self, role, action):

        return check_permission(role, action)


# Test the Guardrail Manager
if __name__ == "__main__":

    manager = GuardrailManager()

    product = {
        "product": "Laptop",
        "price": 50000,
        "quantity": 10
    }

    print("Input Check:", manager.check_input(product))

    print("Product Check:", manager.check_product(product))

    print("Output Check:", manager.check_output(product))

    print("Permission Check:",
          manager.check_user_permission("admin", "write"))