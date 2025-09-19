input_string = "Dhir Is Stupid"

output_string = ""

length = len(input_string)

i = 0
while i < length:
    goofy = input_string[i]
    numerical_input = ord(goofy)

    if numerical_input == ord(" "):
        numerical_input = numerical_input - 3

    if 123 > numerical_input > 119:
        numerical_input = numerical_input - 26
    if 92 > numerical_input > 88:
        numerical_input = numerical_input - 26

    numerical_output = numerical_input + 3
    alphabetical_output = chr(numerical_output)
    output_string = output_string + alphabetical_output
    i = i + 1


print(output_string)
