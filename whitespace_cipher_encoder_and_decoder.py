import tkinter as tk
from tkinter import filedialog
dictionary = {'a':1,'b':2,'c':3,'d':4,'e':5,'f':6,'g':7,'h':8,'i':9,'j':10,'k':11,'l':12,'m':13,'n':14,'o':15,'p':16,'q':17,'r':18,'s':19,'t':20,'u':21,'v':22,'w':23,'x':24,'y':25,'z':26,' ':'|'}
reverse_dictionary = {v:k for k, v in dictionary.items() if k != ' '}

def encode(string):
    output = ""
    for ch in string:
        if ch == " ":
            output += dictionary[" "] + "#"
        elif ch.islower() and ch in dictionary:
            output += " " * dictionary[ch] + "#"
        elif ch.isupper():
            lower = ch.lower()
            output += ":D"
            if lower in dictionary:
                output += " " * dictionary[lower]
            output += "#"
        elif ch.isdigit():
            num_val = int(ch)
            if num_val == 0:
                num_val = 10
            output += ":3"+" "*num_val+"#"
        else:
            output += ch + "#"
    return output

def decode(encoded):
    tokens = encoded.split('#')
    decoded = ""
    for token in tokens:
        if not token:
            continue
        if set(token) == {" "}:
            length = len(token)
            decoded += reverse_dictionary.get(length, "?")
        elif token.startswith(":D"):
            spaces = token[2:]
            length = len(spaces)
            decoded += reverse_dictionary.get(length, "?").upper()
        elif token.startswith(":3"):
            spaces = token[2:]
            length = len(spaces)
            if length == 10:
                decoded += '0'
            else:
                decoded += str(length)
        elif token == "|":
            decoded += " "
        else:
            decoded += token
    return decoded

def get_text_from_file():
    root = tk.Tk()
    root.withdraw()
    root.attributes('-topmost', True)
    filename = filedialog.askopenfilename(
        title = "Select a text file",
        filetypes = [("Text files", ".txt"), ("All files", "*.*")]
    )
    root.destroy()
    if filename:
        with open(filename, "r", encoding = "utf-8") as f:
            return f.read()
    else:
        return None

def save_output_to_file(output):
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    filename = filedialog.asksaveasfilename(
        title="Save output",
        defaultextension = ".txt",
        filetypes=[("Text files", ".txt"), ("All files", "*.*")]
    )
    root.destroy()
    if filename:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"Output saved to '{filename}'")
    else:
        print("Save cancelled.")

def get_text_manual():
    root = tk.Tk()
    root.title("Enter text manually")
    root.geometry("600x400")
    label = tk.Label(root, text = "Enter your text below : ")
    label.pack(pady = 5)
    text_box = tk.Text(root, wrap = 'word', height = 15)
    text_box.pack(expand=True, fill='both', padx = 10, pady = 10)
    result = []
    def submit():
        result.append(text_box.get("1.0", tk.END).rstrip("\n"))
        root.destroy()
    submit_button = tk.Button(root, text = "Submit", command = submit)
    submit_button.pack(pady = 10)
    root.attributes('-topmost', True)
    root.mainloop()
    return result[0] if result else None

while True:
    choice = input("Do you want to Encode or Decode? (E/D, Q to quit) : ").strip().upper()
    if choice == 'Q':
        print("Exiting program.")
        break
    elif choice not in ['E', 'D']:
        print("Invalid choice. Please enter either E (encode) or D (Decode) or Q (Quit).")
        continue
    method = input("Enter text manually or upload a file? (M/F) : ").strip().upper()
    if method == 'F':
        text = get_text_from_file()
        if text is None:
            print("No file selected. Returning to main menu.")
            continue
    elif method == 'M':
        text = get_text_manual()
        if text is None:
            print("No text entered. Returning to main menu.")
            continue
    else:
        print("Invalid choice. Returning to main menu.")
        continue
    if choice == 'E':
        result = encode(text)
        print("\nEncoded output : \n", repr(result))
    elif choice == 'D':
        result = decode(text)
        print("\nDecoded output : \n", result)
    else:
        print("Invalid choice.")
        continue
    save = input("Do you want to save the output to a text file? (y/n) : ").strip().lower()
    if save == 'y':
        save_output_to_file(result)
