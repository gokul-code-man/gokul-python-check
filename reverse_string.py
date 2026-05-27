def rev_string(my_str):
    """Reverse a string.

    Args:
        my_str: The string to reverse

    Returns:
        str: The reversed string
    """
    return my_str[::-1]

# Reversing a string using for loop
def rev_string_loop(my_str):
    """Reverse a string using a for loop.

    Args:
        my_str: The string to reverse

    Returns:
        str: The reversed string
    """
    reversed_str = ""
    for char in my_str:
        reversed_str = char + reversed_str
    return reversed_str

if __name__ == "__main__":
    print(rev_string("hello"))
    print(rev_string_loop("hello"))