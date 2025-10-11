def decimal_to_binary(decimal_num):
    """Converts a decimal integer to its binary string representation."""
    if decimal_num == 0:
        return "0"
    
    binary_str = ""
    num = decimal_num
    
    while num > 0:
        remainder = num % 2
        binary_str = str(remainder) + binary_str
        num = num // 2
        
    return binary_str

# --- Main part of the script ---
if __name__ == "__main__":
    try:
        # Get input from the user
        input_number = int(input("Enter a decimal number to convert to binary: "))
        
        # Perform the conversion
        binary_result = decimal_to_binary(input_number)
        
        # Print the result
        print(f"The binary representation of {input_number} is: {binary_result}")

    except ValueError:
        print("Invalid input. Please enter an integer.")