# ✍️ Your code here: Implement the 'validate_numbers' decorator.
def validate_numbers(func):
    def wrapper(*args,**kwargs):
        result1 = func(*args,**kwargs)
        if(type(result1) != str):
            print(f'{func.__name__}answer ')
        else:
            return "cant execute because there is a string "
        return result1
    return wrapper

# --- Test Cases ---

@validate_numbers
def add_numbers(a, b):
    """This function should run because its arguments will be numbers."""
    return a + b

@validate_numbers
def multiply_numbers(x, y, z):
    """This function should be blocked by the decorator."""
    return x * y * z

# --- Execution ---

# This call should succeed
print(f"Result of add_numbers(10, 20): {add_numbers(10, 20)}")

print("-" * 20)

# This call should fail and be blocked by the decorator
print(f"Result of multiply_numbers(5, 'hello', 3): {multiply_numbers(5, 'hello', 3)}")

# ✍️ Your code here: Implement the 'is_authenticated' decorator.
# Hint: The wrapper will need to inspect the `**kwargs` dictionary.
def is_authenticated(func):
    def wrapped(*args,**kwargs):
        if args or kwargs.get('user') == 'guest':
            print(f"You cant access this page {args}")
            return None
        return func(*args, **kwargs)
    return wrapped
# --- Test Cases ---

@is_authenticated
def view_dashboard(user=None):
    print("Displaying admin dashboard.")

@is_authenticated
def view_public_page(user=None):
    print("Displaying the public page.") # This line should not be reached by the guest

# --- Execution ---

# This call should succeed
view_dashboard(user="admin")

print("-" * 20)

# This call should be blocked
view_public_page(user="guest")