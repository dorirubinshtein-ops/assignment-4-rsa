import tkinter as tk
def encrypt(message,key):
    return ''.join((chr(ord(message[i]) + key) if 'a' <= message[i] <= 'z' else message[i]) for i in range(len(message)))
def decrypt(message, key):
    return ''.join((chr(ord(message[i]) - key) if 'a' <= message[i] <= 'z' else message[i]) for i in range(len(message)))
def on_button_click():
    change_
def main():
    # Create the main window
    import tkinter as tk

    # Function to handle button click and update label with input
    # Create the main window
    root = tk.Tk()
    root.title("Tkinter Input and Output Example")

    # Set the size of the window
    root.geometry("300x200")

    # Create an input field (Entry widget)
    encrypt = tk.Entry(root, width=20)
    encrypt.pack(pady=10)

    # Set default text in the input field
    encrypt.insert(0, "encrypt")

    # Create a button widget
    dc = tk.Button(root, text="decipher", command=on_button_click)
    button.pack(side=tk.LEFT ,padx=10)

    # Create a label to display the output
    output_label = tk.Label(root, text="Output: ")
    output_label.pack(pady=20)

    # Start the Tkinter event loop
    root.mainloop()


main()