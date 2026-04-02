import tkinter as tk
import tkinter.scrolledtext as tksc
from tkinter.filedialog import asksaveasfilename
import subprocess
import platform

# Initialize the main window
root = tk.Tk()
root.title("Network Command GUI")
root.configure(bg="pink")

# --- FUNCTIONS ---

def mSave():
    """Saves the content of the command_textbox to a file."""
    filename = asksaveasfilename(
        defaultextension='.txt',
        filetypes=(('Text files', '*.txt'), ('Python files', '*.py *.pyw'), ('All files', '*.*'))
    )
    if not filename:
        return
    
    with open(filename, mode='w') as file:
        text_to_save = command_textbox.get("1.0", tk.END)
        file.write(text_to_save)

def do_command(command):
    """Executes the network command and updates the GUI text box."""
    global command_textbox, url_entry
    
    # If url_entry is blank, use localhost IP address 
    url_val = url_entry.get().strip()
    if len(url_val) == 0:
        url_val = "::1"

    # Platform specific adjustments
    current_os = platform.system().lower()
    
    # Adjust command based on OS (Linux/OSX needs -c for ping, traceroute for tracert)
    if command == "ping":
        if current_os == "darwin" or current_os == "linux":
            actual_cmd = ["ping", "-c", "4", url_val]
        else:
            actual_cmd = ["ping", url_val]
    elif command == "tracert":
        if current_os == "darwin" or current_os == "linux":
            actual_cmd = ["traceroute", url_val]
        else:
            actual_cmd = ["tracert", url_val]
    else:
        actual_cmd = [command, url_val]

    # Clear textbox and show start message
    command_textbox.delete(1.0, tk.END)
    command_textbox.insert(tk.END, f"{command} working....\n")
    command_textbox.update()

    # Execute command and pipe output to textbox
    try:
        with subprocess.Popen(actual_cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, bufsize=1, universal_newlines=True) as p:
            for line in p.stdout:
                command_textbox.insert(tk.END, line)
                command_textbox.update()
    except Exception as e:
        command_textbox.insert(tk.END, f"\nError: {e}")

# --- GUI LAYOUT ---

# Frame for URL Input
frame_URL = tk.Frame(root, pady=10, bg="pink")
frame_URL.pack()

url_label = tk.Label(
    frame_URL, text="Enter a URL of interest: ", 
    compound="center", font=("comic sans ms", 14), 
    bd=0, relief=tk.FLAT, cursor="heart", 
    fg="mediumpurple3", bg="pink"
)
url_label.pack(side=tk.LEFT)

url_entry = tk.Entry(frame_URL, font=("comic sans ms", 14))
url_entry.pack(side=tk.LEFT)

# Main frame for buttons and output
frame = tk.Frame(root, bg="pink")
frame.pack()

# --- BUTTONS ---

# Styled Ping Button
ping_btn = tk.Button(frame, text="Check to see if a URL is up and active", 
    command=lambda: do_command("ping"),
    compound="center",
    font=("comic sans ms", 12),
    bd=0, 
    relief="flat",
    cursor="heart",
    fg="white",
    bg="pink", activebackground="gray")
ping_btn.pack(pady=2)

# Styled Tracert Button
tracert_btn = tk.Button(frame, text="Trace the path of a URL", 
    command=lambda: do_command("tracert"),
    compound="center",
    font=("comic sans ms", 12),
    bd=0, 
    relief="flat",
    cursor="heart",
    fg="white",
    bg="pink", activebackground="gray")
tracert_btn.pack(pady=2)

# Styled NSLookup Button
nslookup_btn = tk.Button(frame, text="Look up the IP address of a URL", 
    command=lambda: do_command("nslookup"),
    compound="center",
    font=("comic sans ms", 12),
    bd=0, 
    relief="flat",
    cursor="heart",
    fg="white",
    bg="pink", activebackground="gray")
nslookup_btn.pack(pady=2)

# Styled Save Button
save_btn = tk.Button(frame, text="Save Output to File", 
    command=mSave,
    compound="center",
    font=("comic sans ms", 12),
    bd=0, 
    relief="flat",
    cursor="heart",
    fg="mediumpurple3",
    bg="pink", activebackground="gray")
save_btn.pack(pady=10)

# Output Box
command_textbox = tksc.ScrolledText(frame, height=10, width=100)
command_textbox.pack(padx=10, pady=10)

root.mainloop()