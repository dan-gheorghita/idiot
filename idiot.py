import pyinputplus as pyip

# Enter an infinite loop to continuously ask the user for input
while True:
    # Display a prompt to the user asking if they want to know how to keep an idiot busy for hours
    prompt = 'Want to know how to keep an idiot busy for hours?\n'
    # Use pyinputplus to get a yes or no response from the user
    response = pyip.inputYesNo(prompt)
    # If the user responds with 'no', exit the loop
    if response == 'no':
        break
# Print a message to the user thanking them and wishing them a nice day
print('Thank you. Have a nice day.')