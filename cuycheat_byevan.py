import tkinter as tk
from tkinter import ttk, messagebox
import pymem
import pymem.process
from PIL import Image, ImageTk
import base64
import io

class ModernGameEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("CuyCheat - by Evan")
        self.root.geometry("900x700")
        self.root.configure(bg='#0f0f23')
        self.root.resizable(True, True)
        
        # Variables
        self.pm = None
        self.is_connected = False
        
        # Create modern UI
        self.create_hero_section()
        self.create_connection_section()
        self.create_editor_section()
        self.create_log_section()
        
    def create_hero_section(self):
        # Hero Frame
        hero_frame = tk.Frame(self.root, bg='#1a1a2e', height=120)
        hero_frame.pack(fill='x', padx=0, pady=0)
        hero_frame.pack_propagate(False)
        
        # Hero Content
        hero_content = tk.Frame(hero_frame, bg='#1a1a2e')
        hero_content.pack(expand=True, fill='both', padx=40)
        
        # Title and Subtitle
        title_frame = tk.Frame(hero_content, bg='#1a1a2e')
        title_frame.pack(side='left', fill='y', pady=20)
        
        tk.Label(title_frame, text="🎮 CuyCheat - by Evan", 
                font=('Arial', 24, 'bold'), 
                fg='#00ff88', bg='#1a1a2e').pack(anchor='w')
        
        tk.Label(title_frame, text="Advanced Memory Editor for Offline Games", 
                font=('Arial', 10), 
                fg='#8a8ab5', bg='#1a1a2e').pack(anchor='w')
        
        # Stats Frame
        stats_frame = tk.Frame(hero_content, bg='#1a1a2e')
        stats_frame.pack(side='right', fill='y', pady=20)
        
        self.connection_indicator = tk.Label(stats_frame, text="● Offline", 
                                           font=('Arial', 10, 'bold'),
                                           fg='#ff4444', bg='#1a1a2e')
        self.connection_indicator.pack(side='right', padx=10)
        
        tk.Label(stats_frame, text="Status:", 
                font=('Arial', 9), fg='#8a8ab5', bg='#1a1a2e').pack(side='right')
    
    def create_connection_section(self):
        # Connection Frame
        conn_frame = tk.Frame(self.root, bg='#16213e', bd=0)
        conn_frame.pack(fill='x', padx=20, pady=15)
        
        # Connection Content
        tk.Label(conn_frame, text="Game Connection", 
                font=('Arial', 12, 'bold'), 
                fg='#00ff88', bg='#16213e').pack(anchor='w', pady=(0, 10))
        
        input_frame = tk.Frame(conn_frame, bg='#16213e')
        input_frame.pack(fill='x')
        
        # Game Process Input
        input_left = tk.Frame(input_frame, bg='#16213e')
        input_left.pack(side='left', fill='x', expand=True)
        
        tk.Label(input_left, text="Process Name:", 
                font=('Arial', 9), fg='#e0e0ff', bg='#16213e').pack(anchor='w')
        
        entry_frame = tk.Frame(input_left, bg='#0f3460', bd=1, relief='solid')
        entry_frame.pack(fill='x', pady=(5, 0))
        
        self.game_entry = tk.Entry(entry_frame, font=('Arial', 11), 
                                 bg='#0f3460', fg='white', insertbackground='white',
                                 bd=0, relief='flat')
        self.game_entry.pack(fill='x', padx=10, pady=8)
        self.game_entry.insert(0, "contoh: game.exe")
        
        # Connect Button
        input_right = tk.Frame(input_frame, bg='#16213e')
        input_right.pack(side='right', padx=(10, 0))
        
        self.connect_btn = tk.Button(input_right, text="🚀 Connect to Game", 
                                   font=('Arial', 10, 'bold'),
                                   bg='#00cc66', fg='white',
                                   bd=0, relief='flat', padx=20, pady=10,
                                   command=self.connect_game)
        self.connect_btn.pack()
    
    def create_editor_section(self):
        # Editor Frame
        editor_frame = tk.Frame(self.root, bg='#16213e')
        editor_frame.pack(fill='x', padx=20, pady=10)
        
        # Editor Title
        tk.Label(editor_frame, text="Memory Editor", 
                font=('Arial', 12, 'bold'), 
                fg='#00ff88', bg='#16213e').pack(anchor='w', pady=(0, 15))
        
        # Configuration Grid
        config_frame = tk.Frame(editor_frame, bg='#16213e')
        config_frame.pack(fill='x', pady=10)
        
        # Base Offset
        tk.Label(config_frame, text="Base Offset (Hex):", 
                font=('Arial', 9), fg='#e0e0ff', bg='#16213e').grid(row=0, column=0, sticky='w', padx=(0, 10), pady=5)
        
        base_frame = tk.Frame(config_frame, bg='#0f3460', bd=1, relief='solid')
        base_frame.grid(row=0, column=1, padx=(0, 20), pady=5, sticky='ew')
        
        self.base_entry = tk.Entry(base_frame, font=('Arial', 11), 
                                 bg='#0f3460', fg='white', insertbackground='white',
                                 bd=0, relief='flat')
        self.base_entry.pack(fill='x', padx=10, pady=8)
        self.base_entry.insert(0, "052A8500")
        
        # Offsets - PERBAIKAN DI SINI
        tk.Label(config_frame, text="Pointer Chain (Hex):", 
                font=('Arial', 9), fg='#e0e0ff', bg='#16213e').grid(row=0, column=2, sticky='w', padx=(0, 10), pady=5)
        
        # Frame untuk offsets entry
        offsets_frame = tk.Frame(config_frame, bg='#0f3460', bd=1, relief='solid')
        offsets_frame.grid(row=0, column=3, padx=(0, 20), pady=5, sticky='ew')
        
        self.offsets_entry = tk.Entry(offsets_frame, font=('Arial', 11),  # PERBAIKAN: offsets_frame bukan offsets_entry
                                    bg='#0f3460', fg='white', insertbackground='white',
                                    bd=0, relief='flat')
        self.offsets_entry.pack(fill='x', padx=10, pady=8)
        self.offsets_entry.insert(0, "100,3D0,28,4F4")
        
        # Configure grid weights
        config_frame.columnconfigure(1, weight=1)
        config_frame.columnconfigure(3, weight=2)
        
        # Value Display and Controls
        value_frame = tk.Frame(editor_frame, bg='#1a1a2e', bd=1, relief='solid')
        value_frame.pack(fill='x', pady=15)
        
        # Current Value
        value_left = tk.Frame(value_frame, bg='#1a1a2e')
        value_left.pack(side='left', fill='both', expand=True, padx=20, pady=15)
        
        tk.Label(value_left, text="Current Value", 
                font=('Arial', 9), fg='#8a8ab5', bg='#1a1a2e').pack(anchor='w')
        
        self.current_value_display = tk.Label(value_left, text="---", 
                                            font=('Arial', 32, 'bold'), 
                                            fg='#00ff88', bg='#1a1a2e')
        self.current_value_display.pack(anchor='w', pady=(5, 0))
        
        # Controls
        value_right = tk.Frame(value_frame, bg='#1a1a2e')
        value_right.pack(side='right', padx=20, pady=15)
        
        # New Value Input
        tk.Label(value_right, text="New Value", 
                font=('Arial', 9), fg='#8a8ab5', bg='#1a1a2e').pack(anchor='w')
        
        new_val_frame = tk.Frame(value_right, bg='#0f3460', bd=1, relief='solid')
        new_val_frame.pack(fill='x', pady=(5, 10))
        
        self.new_value_entry = tk.Entry(new_val_frame, font=('Arial', 11), 
                                      bg='#0f3460', fg='white', insertbackground='white',
                                      bd=0, relief='flat')
        self.new_value_entry.pack(fill='x', padx=10, pady=8)
        
        # Buttons
        btn_frame = tk.Frame(value_right, bg='#1a1a2e')
        btn_frame.pack(fill='x')
        
        self.read_btn = tk.Button(btn_frame, text="📖 Read Memory", 
                                font=('Arial', 10, 'bold'),
                                bg='#3498db', fg='white', bd=0,
                                padx=15, pady=8, state='disabled',
                                command=self.read_value)
        self.read_btn.pack(side='left', padx=(0, 5))
        
        self.write_btn = tk.Button(btn_frame, text="✏️ Write Value", 
                                 font=('Arial', 10, 'bold'),
                                 bg='#e74c3c', fg='white', bd=0,
                                 padx=15, pady=8, state='disabled',
                                 command=self.write_value)
        self.write_btn.pack(side='left')
    
    def create_log_section(self):
        # Log Frame
        log_frame = tk.Frame(self.root, bg='#16213e')
        log_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Log Header
        log_header = tk.Frame(log_frame, bg='#1a1a2e')
        log_header.pack(fill='x', pady=(0, 5))
        
        tk.Label(log_header, text="Activity Log", 
                font=('Arial', 12, 'bold'), 
                fg='#00ff88', bg='#1a1a2e').pack(side='left')
        
        # Clear Log Button
        tk.Button(log_header, text="Clear Log", 
                 font=('Arial', 8), 
                 bg='#34495e', fg='white', bd=0,
                 command=self.clear_log).pack(side='right')
        
        # Log Text Area
        log_text_frame = tk.Frame(log_frame, bg='#0f0f23', bd=1, relief='solid')
        log_text_frame.pack(fill='both', expand=True)
        
        self.log_text = tk.Text(log_text_frame, height=8, font=('Consolas', 9), 
                              bg='#0a0a1a', fg='#00ff88', wrap='word',
                              insertbackground='#00ff88', selectbackground='#2a2a5a')
        self.log_text.pack(fill='both', expand=True, padx=2, pady=2)
        
        # Scrollbar for log
        scrollbar = ttk.Scrollbar(self.log_text)
        scrollbar.pack(side='right', fill='y')
        self.log_text.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.log_text.yview)
        
        # Welcome message
        self.log_message("🚀 CuyCheat - by Evan initialized")
        self.log_message("💡 Connect to a game process to begin")
    
    def log_message(self, message):
        self.log_text.insert('end', f"> {message}\n")
        self.log_text.see('end')
    
    def clear_log(self):
        self.log_text.delete('1.0', 'end')
        self.log_message("📋 Log cleared")
    
    def connect_game(self):
        game_name = self.game_entry.get().strip()
        if not game_name or game_name == "contoh: game.exe":
            messagebox.showerror("Error", "Please enter a valid game process name!")
            return
        
        try:
            self.pm = pymem.Pymem(game_name)
            self.is_connected = True
            
            # Update UI
            self.connection_indicator.config(text="● Connected", fg='#00ff88')
            self.connect_btn.config(text="🔌 Disconnect", bg='#e74c3c', command=self.disconnect_game)
            self.read_btn.config(state='normal', bg='#2980b9')
            self.write_btn.config(state='normal', bg='#c0392b')
            
            self.log_message(f"✅ Successfully connected to {game_name}")
            self.log_message("💾 Ready to read/write memory")
            
        except Exception as e:
            self.log_message(f"❌ Connection failed: {str(e)}")
            messagebox.showerror("Connection Error", 
                               f"Failed to connect to {game_name}\n\n"
                               f"Make sure:\n"
                               f"• Game is running\n"
                               f"• Process name is correct\n"
                               f"• Game is not protected by anti-cheat")
    
    def disconnect_game(self):
        self.is_connected = False
        self.pm = None
        
        # Update UI
        self.connection_indicator.config(text="● Offline", fg='#ff4444')
        self.connect_btn.config(text="🚀 Connect to Game", bg='#00cc66', command=self.connect_game)
        self.read_btn.config(state='disabled', bg='#34495e')
        self.write_btn.config(state='disabled', bg='#34495e')
        self.current_value_display.config(text="---")
        
        self.log_message("🔌 Disconnected from game")
    
    def read_value(self):
        if not self.is_connected:
            return
        
        try:
            base_offset = int(self.base_entry.get().strip(), 16)
            offsets_str = self.offsets_entry.get().strip()
            offsets = [int(offset.strip(), 16) for offset in offsets_str.split(',')]
            
            module_base = pymem.process.module_from_name(self.pm.process_handle, self.game_entry.get().strip()).lpBaseOfDll
            
            address = module_base + base_offset
            for offset in offsets:
                address = self.pm.read_ulonglong(address) + offset
            
            current_value = self.pm.read_int(address)
            
            # Update display
            self.current_value_display.config(text=str(current_value))
            
            self.log_message(f"📖 Read value: {current_value} from {hex(address)}")
            
        except Exception as e:
            self.log_message(f"❌ Read error: {str(e)}")
            messagebox.showerror("Read Error", f"Failed to read memory!\n\nError: {str(e)}")
    
    def write_value(self):
        if not self.is_connected:
            return
        
        try:
            new_value = self.new_value_entry.get().strip()
            if not new_value:
                messagebox.showerror("Error", "Please enter a new value!")
                return
            
            new_value = int(new_value)
            
            base_offset = int(self.base_entry.get().strip(), 16)
            offsets_str = self.offsets_entry.get().strip()
            offsets = [int(offset.strip(), 16) for offset in offsets_str.split(',')]
            
            module_base = pymem.process.module_from_name(self.pm.process_handle, self.game_entry.get().strip()).lpBaseOfDll
            
            address = module_base + base_offset
            for offset in offsets:
                address = self.pm.read_ulonglong(address) + offset
            
            self.pm.write_int(address, new_value)
            
            # Update display
            self.current_value_display.config(text=str(new_value))
            
            self.log_message(f"✏️ Wrote value: {new_value} to {hex(address)}")
            self.log_message("✅ Memory modification successful!")
            
            messagebox.showinfo("Success", f"Successfully updated value to {new_value}!")
            
        except Exception as e:
            self.log_message(f"❌ Write error: {str(e)}")
            messagebox.showerror("Write Error", f"Failed to write memory!\n\nError: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ModernGameEditor(root)
    root.mainloop()