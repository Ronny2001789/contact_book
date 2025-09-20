import tkinter as tk
from tkinter import messagebox, simpledialog
import storage
import math
import time

contacts = storage.load_contacts()

# === Enhanced Neon Color Palette ===
COLORS = {
    'bg_main': '#0a0a0a',
    'bg_secondary': '#111111',
    'bg_accent': '#1a1a1a',
    'neon_green': '#39ff14',
    'neon_pink': '#ff1aff',
    'neon_cyan': '#00ffff',
    'neon_purple': '#8a2be2',
    'neon_orange': '#ff4500',
    'neon_yellow': '#ffff00',
    'neon_red': '#ff0040',
    'electric_blue': '#0080ff',
    'hot_pink': '#ff1493',
    'lime': '#32cd32',
    'gold': '#ffd700'
}

# Dynamic color cycling for different elements
color_cycle = [COLORS['neon_green'], COLORS['neon_pink'], COLORS['neon_cyan'], 
               COLORS['electric_blue'], COLORS['hot_pink'], COLORS['neon_yellow']]

# === Global Animation State ===
animation_time = 0
glow_intensity = 0

# === Enhanced Functions ===
def refresh_listbox(search_term=""):
    listbox.delete(0, tk.END)
    for name, info in sorted(contacts.items()):
        if search_term.lower() in name.lower():
            display_text = f"⚡ {name} ⟩ {info['phone']} ⟩ {info['email']} ⚡"
            listbox.insert(tk.END, display_text)
    
    # Apply rainbow effect to items
    for i in range(listbox.size()):
        color = color_cycle[i % len(color_cycle)]
        listbox.itemconfig(i, fg=color)

def add_contact():
    name = entry_name.get().strip()
    phone = entry_phone.get().strip()
    email = entry_email.get().strip()
    
    if not name or not phone or not email:
        show_neon_message("⚠️ INPUT ERROR", "All fields are required!", "warning")
        return
    
    contacts[name] = {"phone": phone, "email": email}
    storage.save_contacts(contacts)
    refresh_listbox()
    show_neon_message("✅ SUCCESS", f"Contact '{name}' added successfully!", "success")
    
    # Clear fields with animation
    animate_clear_fields()

def delete_contact():
    selected = listbox.curselection()
    if not selected:
        show_neon_message("⚠️ SELECTION ERROR", "No contact selected for deletion", "warning")
        return
    
    name = listbox.get(selected[0]).split(" ⟩ ")[0].replace("⚡ ", "")
    del contacts[name]
    storage.save_contacts(contacts)
    refresh_listbox()
    show_neon_message("🗑️ DELETED", f"Contact '{name}' deleted successfully!", "info")

def edit_contact():
    selected = listbox.curselection()
    if not selected:
        show_neon_message("⚠️ SELECTION ERROR", "No contact selected for editing", "warning")
        return
    
    name = listbox.get(selected[0]).split(" ⟩ ")[0].replace("⚡ ", "")
    
    # Custom neon dialogs
    phone = create_neon_dialog("Edit Phone", "Enter new phone number:", contacts[name]['phone'])
    if phone is None:
        return
    
    email = create_neon_dialog("Edit Email", "Enter new email address:", contacts[name]['email'])
    if email is None:
        return
    
    contacts[name] = {"phone": phone, "email": email}
    storage.save_contacts(contacts)
    refresh_listbox()
    show_neon_message("🔧 UPDATED", f"Contact '{name}' updated successfully!", "success")

def search_contacts(event):
    term = entry_search.get()
    refresh_listbox(term)
    
    # Highlight search term
    if term:
        entry_search.config(fg=COLORS['neon_yellow'])
    else:
        entry_search.config(fg=COLORS['neon_cyan'])

def show_neon_message(title, message, msg_type):
    """Custom neon message box"""
    colors = {
        'success': COLORS['neon_green'],
        'warning': COLORS['neon_orange'],
        'error': COLORS['neon_red'],
        'info': COLORS['neon_cyan']
    }
    
    # Flash the window border
    root.config(highlightbackground=colors[msg_type], highlightthickness=3)
    root.after(1000, lambda: root.config(highlightthickness=0))
    
    messagebox.showinfo(title, message)

def create_neon_dialog(title, prompt, initial=""):
    """Create a more visually appealing dialog"""
    return simpledialog.askstring(title, prompt, initialvalue=initial)

def animate_clear_fields():
    """Animate clearing input fields"""
    fields = [entry_name, entry_phone, entry_email]
    
    def clear_step(step=0):
        if step < len(fields):
            fields[step].delete(0, tk.END)
            fields[step].config(fg=COLORS['neon_green'])
            root.after(100, lambda: clear_step(step + 1))
        else:
            # Reset colors
            for field in fields:
                field.config(fg=COLORS['neon_cyan'])
    
    clear_step()

# === GUI Setup ===
root = tk.Tk()
root.title("🌌 CYBERPUNK CONTACT NEXUS 🌌")
root.geometry("800x700")
root.configure(bg=COLORS['bg_main'])
root.resizable(True, True)

# Add window glow effect
root.configure(highlightbackground=COLORS['neon_cyan'], highlightthickness=1)

# === Title with Animated Glow ===
title_frame = tk.Frame(root, bg=COLORS['bg_main'])
title_frame.pack(pady=20)

title_label = tk.Label(title_frame, text="◊◊◊ CYBERPUNK CONTACT NEXUS ◊◊◊", 
                       bg=COLORS['bg_main'], fg=COLORS['neon_cyan'],
                       font=("Orbitron", 20, "bold"))
title_label.pack()

subtitle_label = tk.Label(title_frame, text="⟨ NEURAL NETWORK DATABASE ⟩", 
                          bg=COLORS['bg_main'], fg=COLORS['neon_pink'],
                          font=("Consolas", 12, "bold"))
subtitle_label.pack()

# === Enhanced Input Section ===
input_frame = tk.Frame(root, bg=COLORS['bg_main'], relief="raised", bd=2)
input_frame.pack(pady=15, padx=20, fill="x")

def create_neon_field(parent, label_text, row, icon="◉"):
    # Label with icon
    label = tk.Label(parent, text=f"{icon} {label_text}:", 
                     bg=COLORS['bg_main'], fg=COLORS['neon_green'], 
                     font=("Orbitron", 12, "bold"))
    label.grid(row=row, column=0, sticky="w", pady=8, padx=10)
    
    # Enhanced entry field
    entry = tk.Entry(parent, bg=COLORS['bg_secondary'], fg=COLORS['neon_cyan'],
                     insertbackground=COLORS['neon_yellow'], 
                     font=("Consolas", 12), width=40, relief="flat", bd=0)
    entry.grid(row=row, column=1, pady=8, padx=10, ipady=5)
    
    # Add subtle border
    entry.config(highlightbackground=COLORS['neon_cyan'], highlightthickness=1)
    
    return entry

entry_name = create_neon_field(input_frame, "NAME", 0, "👤")
entry_phone = create_neon_field(input_frame, "PHONE", 1, "📱")
entry_email = create_neon_field(input_frame, "EMAIL", 2, "📧")

# === Enhanced Button Section ===
button_frame = tk.Frame(root, bg=COLORS['bg_main'])
button_frame.pack(pady=15)

def create_neon_button(parent, text, command, icon="◆"):
    btn = tk.Button(parent, text=f"{icon} {text}", command=command,
                    bg=COLORS['bg_secondary'], fg=COLORS['neon_green'],
                    activebackground=COLORS['bg_accent'], 
                    activeforeground=COLORS['neon_yellow'],
                    font=("Orbitron", 11, "bold"), relief="flat", bd=0,
                    padx=20, pady=10, cursor="hand2")
    
    # Add hover effects
    def on_enter(e):
        btn.config(bg=COLORS['bg_accent'], fg=COLORS['neon_yellow'])
    
    def on_leave(e):
        btn.config(bg=COLORS['bg_secondary'], fg=btn.current_color)
    
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    btn.current_color = COLORS['neon_green']
    
    return btn

btn_add = create_neon_button(button_frame, "ADD CONTACT", add_contact, "⚡")
btn_delete = create_neon_button(button_frame, "DELETE CONTACT", delete_contact, "🗑️")
btn_edit = create_neon_button(button_frame, "EDIT CONTACT", edit_contact, "🔧")

btn_add.pack(side=tk.LEFT, padx=10)
btn_delete.pack(side=tk.LEFT, padx=10)
btn_edit.pack(side=tk.LEFT, padx=10)

# === Enhanced Search Section ===
search_frame = tk.Frame(root, bg=COLORS['bg_main'])
search_frame.pack(pady=15)

search_label = tk.Label(search_frame, text="🔍 NEURAL SEARCH:", 
                        bg=COLORS['bg_main'], fg=COLORS['hot_pink'], 
                        font=("Orbitron", 12, "bold"))
search_label.pack(side=tk.LEFT, padx=10)

entry_search = tk.Entry(search_frame, bg=COLORS['bg_secondary'], fg=COLORS['neon_cyan'],
                        insertbackground=COLORS['neon_yellow'], 
                        font=("Consolas", 12), width=50, relief="flat", bd=0)
entry_search.pack(side=tk.LEFT, ipady=5)
entry_search.bind("<KeyRelease>", search_contacts)

# === Enhanced Listbox ===
list_frame = tk.Frame(root, bg=COLORS['bg_main'])
list_frame.pack(pady=15, padx=20, fill="both", expand=True)

# Listbox with scrollbar
scrollbar = tk.Scrollbar(list_frame, bg=COLORS['bg_secondary'])
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

listbox = tk.Listbox(list_frame, width=85, height=15, 
                     bg=COLORS['bg_secondary'], fg=COLORS['neon_cyan'],
                     font=("Consolas", 11), selectbackground=COLORS['neon_purple'], 
                     selectforeground=COLORS['bg_main'], relief="flat", bd=0,
                     activestyle="none", yscrollcommand=scrollbar.set)
listbox.pack(side=tk.LEFT, fill="both", expand=True)
scrollbar.config(command=listbox.yview)

# === Status Bar ===
status_frame = tk.Frame(root, bg=COLORS['bg_secondary'], relief="sunken", bd=1)
status_frame.pack(side=tk.BOTTOM, fill=tk.X)

status_label = tk.Label(status_frame, text="⟨ SYSTEM READY ⟩ Neural Network Online", 
                        bg=COLORS['bg_secondary'], fg=COLORS['lime'], 
                        font=("Consolas", 10))
status_label.pack(side=tk.LEFT, padx=10, pady=3)

contact_count = tk.Label(status_frame, text=f"Contacts: {len(contacts)}", 
                         bg=COLORS['bg_secondary'], fg=COLORS['neon_cyan'], 
                         font=("Consolas", 10))
contact_count.pack(side=tk.RIGHT, padx=10, pady=3)

# === Advanced Animations ===
def rainbow_title_animation():
    global animation_time
    
    # Cycle through colors for title
    color_index = int(animation_time / 10) % len(color_cycle)
    title_label.config(fg=color_cycle[color_index])
    
    # Pulse effect for subtitle
    pulse_color = color_cycle[(color_index + 2) % len(color_cycle)]
    subtitle_label.config(fg=pulse_color)
    
    animation_time += 1
    root.after(100, rainbow_title_animation)

def breathing_button_animation():
    global glow_intensity
    
    # Create breathing glow effect
    intensity = (math.sin(glow_intensity) + 1) / 2  # 0 to 1
    
    buttons = [btn_add, btn_delete, btn_edit]
    colors = [COLORS['neon_green'], COLORS['neon_red'], COLORS['neon_orange']]
    
    for i, btn in enumerate(buttons):
        if intensity > 0.7:
            btn.current_color = colors[i]
            btn.config(fg=colors[i])
        else:
            dimmed_color = COLORS['neon_cyan']
            btn.current_color = dimmed_color
            btn.config(fg=dimmed_color)
    
    glow_intensity += 0.1
    root.after(50, breathing_button_animation)

def matrix_rain_effect():
    """Subtle matrix-like animation in status bar"""
    chars = "◦◉●○◌◎⚬⚭⚮⚯"
    import random
    
    def update_status():
        char = random.choice(chars)
        current_time = time.strftime("%H:%M:%S")
        status_text = f"⟨ NEURAL NET ACTIVE ⟩ {char} {current_time} {char}"
        status_label.config(text=status_text)
        
        # Update contact count
        contact_count.config(text=f"Database: {len(contacts)} entries")
        
        root.after(2000, update_status)
    
    update_status()

def selection_pulse():
    """Pulse effect for selected items"""
    selected = listbox.curselection()
    if selected:
        current_time = time.time()
        pulse = math.sin(current_time * 5) * 0.5 + 0.5
        
        if pulse > 0.5:
            listbox.itemconfig(selected[0], fg=COLORS['neon_yellow'])
        else:
            listbox.itemconfig(selected[0], fg=COLORS['hot_pink'])
    
    root.after(100, selection_pulse)

# Initialize display and start animations
refresh_listbox()
rainbow_title_animation()
breathing_button_animation()
matrix_rain_effect()
selection_pulse()

# === Window Close Animation ===
def on_closing():
    # Brief flash before closing
    root.config(bg=COLORS['neon_cyan'])
    root.after(100, lambda: root.config(bg=COLORS['bg_main']))
    root.after(200, root.destroy)

root.protocol("WM_DELETE_WINDOW", on_closing)
root.mainloop()