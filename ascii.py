char=input("Enter a single character:")
if len( char )!= 1:
    print("Error :Please enter exactly one character.")
else:
    ascii_value=ord( char )  

    print(f"Character:{char}")
    print(f"ASCII Value:{ascii_value}")
    if char.isalpha():
        print("Category:Letter")
    elif char.isdigit():
        print("Category:Digit")
    else:
        print("Category:Symbol")        
