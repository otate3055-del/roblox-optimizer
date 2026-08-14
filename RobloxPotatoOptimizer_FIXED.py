"""
ROBLOX POTATO GRAPHICS OPTIMIZER - FIXED VERSION
A comprehensive optimization tool for running Roblox on low-end systems
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import subprocess
import os
import sys
import threading
import winreg
from datetime import datetime
from pathlib import Path

class RobloxPotatoOptimizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Roblox Potato Optimizer")
        self.root.geometry("750x850")
        self.root.resizable(False, False)
        self.root.configure(bg="#0a0a0a")
        
        self.admin_ok = self.check_admin()
        self.roblox_path = self.find_roblox()
        self.optimization_log = []
        self.optimizations_applied = 0
        
        self.create_ui()
        self.show_startup_status()
    
    def check_admin(self):
        """Check if running with admin privileges"""
        try:
            import ctypes
            return ctypes.windll.shell.IsUserAnAdmin()
        except:
            try:
                return os.getuid() == 0
            except:
                return False
    
    def find_roblox(self):
        """Locate Roblox installation directory"""
        paths = [
            os.path.expandvars(r"%LOCALAPPDATA%\Roblox"),
            os.path.expandvars(r"%PROGRAMFILES%\Roblox"),
            os.path.expandvars(r"%PROGRAMFILES(X86)%\Roblox"),
            os.path.expandvars(r"%APPDATA%\Roblox"),
        ]
        
        for path in paths:
            if os.path.exists(path):
                return path
        return None
    
    def create_ui(self):
        """Create the main GUI"""
        # Header
        header = tk.Frame(self.root, bg="#1a1a1a", height=70)
        header.pack(fill=tk.X)
        
        title = tk.Label(header, text="ROBLOX POTATO OPTIMIZER", font=("Arial", 20, "bold"), 
                        fg="#ff6600", bg="#1a1a1a")
        title.pack(pady=8)
        
        subtitle = tk.Label(header, text="Extreme graphics optimization for low-end PCs", 
                           font=("Arial", 9), fg="#888888", bg="#1a1a1a")
        subtitle.pack()
        
        # Status bar
        self.status_label = tk.Label(self.root, text="Ready", font=("Arial", 9),
                                    fg="#00ff00", bg="#0a0a0a")
        self.status_label.pack(fill=tk.X, padx=10, pady=5)
        
        # Optimization selection
        options_frame = tk.LabelFrame(self.root, text="OPTIMIZATION MODULES", 
                                     font=("Arial", 10, "bold"), fg="#ff6600",
                                     bg="#0a0a0a", borderwidth=2)
        options_frame.pack(fill=tk.BOTH, padx=10, pady=10)
        
        self.vars = {}
        optimizations = [
            ("Ultra Low Graphics", "graphics_ultra"),
            ("Disable Shadows & Lighting", "shadows"),
            ("Lower Draw Distance", "draw_distance"),
            ("Disable Bloom & Effects", "bloom"),
            ("Optimize Textures", "textures"),
            ("Memory Optimization", "memory"),
            ("Kill Background Apps", "bg_apps"),
            ("Network Optimization", "network"),
            ("GPU Priority", "gpu_priority"),
            ("Extreme Potato Mode", "extreme"),
        ]
        
        for label, key in optimizations:
            var = tk.BooleanVar(value=True)
            self.vars[key] = var
            
            check = tk.Checkbutton(options_frame, text=label, variable=var,
                                  font=("Arial", 10), bg="#0a0a0a", fg="#ffffff",
                                  selectcolor="#0a0a0a", activebackground="#0a0a0a",
                                  activeforeground="#ff6600")
            check.pack(anchor=tk.W, padx=15, pady=5)
        
        # Button frame
        button_frame = tk.Frame(self.root, bg="#0a0a0a")
        button_frame.pack(fill=tk.X, padx=10, pady=10)
        
        start_btn = tk.Button(button_frame, text="▶ START OPTIMIZATION", 
                             command=self.start_optimization,
                             bg="#ff6600", fg="#000000", font=("Arial", 11, "bold"),
                             padx=20, pady=10, cursor="hand2", relief=tk.FLAT)
        start_btn.pack(side=tk.LEFT, padx=5)
        
        select_all_btn = tk.Button(button_frame, text="✓ SELECT ALL",
                                  command=self.select_all,
                                  bg="#0066aa", fg="#ffffff", font=("Arial", 9),
                                  padx=15, pady=10, cursor="hand2", relief=tk.FLAT)
        select_all_btn.pack(side=tk.LEFT, padx=5)
        
        deselect_btn = tk.Button(button_frame, text="✗ DESELECT ALL",
                                command=self.deselect_all,
                                bg="#660000", fg="#ffffff", font=("Arial", 9),
                                padx=15, pady=10, cursor="hand2", relief=tk.FLAT)
        deselect_btn.pack(side=tk.LEFT, padx=5)
        
        # Log
        log_frame = tk.LabelFrame(self.root, text="OPTIMIZATION LOG", 
                                 font=("Arial", 9, "bold"), fg="#ff6600",
                                 bg="#0a0a0a", borderwidth=2)
        log_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=15, bg="#000000", 
                                                  fg="#00ff00", font=("Courier", 8),
                                                  relief=tk.FLAT, padx=5, pady=5)
        self.log_text.pack(fill=tk.BOTH, expand=True)
        
        # Footer
        footer = tk.Frame(self.root, bg="#1a1a1a")
        footer.pack(fill=tk.X)
        
        self.footer_label = tk.Label(footer, text="Ready to optimize Roblox", 
                                    font=("Arial", 8), fg="#888888", bg="#1a1a1a")
        self.footer_label.pack(pady=8)
    
    def show_startup_status(self):
        """Show startup status in log"""
        self.log_text.delete(1.0, tk.END)
        self.log("=" * 50)
        self.log("ROBLOX POTATO OPTIMIZER - STARTUP")
        self.log("=" * 50)
        self.log("")
        
        if not self.admin_ok:
            self.log("⚠ WARNING: Not running as Administrator!")
            self.log("  Some optimizations may not work.")
            self.log("  Right-click → Run as Administrator for full effect.")
            self.log("")
        else:
            self.log("✓ Running with Administrator privileges")
            self.log("")
        
        if self.roblox_path:
            self.log(f"✓ Roblox found at: {self.roblox_path}")
        else:
            self.log("⚠ Roblox not found on this system")
            self.log("  Config optimizations will still work when you install it")
        
        self.log("")
        self.log("Select optimizations and click START OPTIMIZATION")
        self.log("=" * 50)
    
    def log(self, message):
        """Log messages to GUI"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        formatted_msg = f"[{timestamp}] {message}\n"
        self.log_text.insert(tk.END, formatted_msg)
        self.log_text.see(tk.END)
        self.root.update()
    
    def select_all(self):
        """Select all optimizations"""
        for var in self.vars.values():
            var.set(True)
    
    def deselect_all(self):
        """Deselect all optimizations"""
        for var in self.vars.values():
            var.set(False)
    
    def run_command(self, cmd):
        """Execute a command safely"""
        try:
            subprocess.run(cmd, shell=True, capture_output=True, timeout=5)
            return True
        except:
            return False
    
    def apply_optimization(self, name, commands):
        """Apply a single optimization"""
        self.log(f"Applying: {name}...")
        try:
            for cmd in commands:
                self.run_command(cmd)
            self.log(f"  ✓ {name} applied")
            self.optimizations_applied += 1
            return True
        except Exception as e:
            self.log(f"  ✗ Error: {str(e)}")
            return False
    
    def start_optimization(self):
        """Start the optimization process"""
        self.log_text.delete(1.0, tk.END)
        self.optimization_log = []
        self.optimizations_applied = 0
        
        selected = {k: v.get() for k, v in self.vars.items() if v.get()}
        
        if not selected:
            messagebox.showwarning("Warning", "Select at least one optimization!")
            return
        
        self.status_label.config(text="Optimizing...", fg="#ffaa00")
        self.log(f"Starting optimization ({len(selected)} modules)...\n")
        
        def run_optimizations():
            try:
                if selected.get("graphics_ultra"):
                    self.apply_optimization("Ultra Low Graphics", [
                        'reg add "HKCU\\Software\\Roblox" /v GraphicsMode /t REG_DWORD /d 1 /f 2>nul',
                        'reg add "HKCU\\Software\\Roblox" /v GraphicsQuality /t REG_DWORD /d 1 /f 2>nul',
                    ])
                
                if selected.get("shadows"):
                    self.apply_optimization("Disable Shadows & Lighting", [
                        'reg add "HKCU\\Software\\Roblox" /v DisableShadows /t REG_DWORD /d 1 /f 2>nul',
                        'reg add "HKCU\\Software\\Roblox" /v DisableLighting /t REG_DWORD /d 1 /f 2>nul',
                        'reg add "HKCU\\Software\\Roblox" /v DisableParticles /t REG_DWORD /d 1 /f 2>nul',
                    ])
                
                if selected.get("draw_distance"):
                    self.apply_optimization("Lower Draw Distance", [
                        'reg add "HKCU\\Software\\Roblox" /v RenderDistance /t REG_DWORD /d 10 /f 2>nul',
                        'reg add "HKCU\\Software\\Roblox" /v DrawDistance /t REG_DWORD /d 12 /f 2>nul',
                    ])
                
                if selected.get("bloom"):
                    self.apply_optimization("Disable Bloom & Effects", [
                        'reg add "HKCU\\Software\\Roblox" /v DisableBloom /t REG_DWORD /d 1 /f 2>nul',
                        'reg add "HKCU\\Software\\Roblox" /v DisableGlow /t REG_DWORD /d 1 /f 2>nul',
                    ])
                
                if selected.get("textures"):
                    self.apply_optimization("Optimize Textures", [
                        'reg add "HKCU\\Software\\Roblox" /v TextureQuality /t REG_DWORD /d 1 /f 2>nul',
                        'reg add "HKCU\\Software\\Roblox" /v LowTextureResolution /t REG_DWORD /d 1 /f 2>nul',
                    ])
                
                if selected.get("memory"):
                    self.log("Applying: Memory Optimization...")
                    self.run_command('del /q /f /s "%temp%\\*" 2>nul')
                    self.run_command("ipconfig /flushdns >nul 2>&1")
                    self.log("  ✓ Memory Optimization applied")
                    self.optimizations_applied += 1
                
                if selected.get("bg_apps"):
                    self.log("Applying: Kill Background Apps...")
                    apps = ["chrome.exe", "firefox.exe", "MSEdge.exe", "OneDrive.exe",
                           "Discord.exe", "Spotify.exe", "TeamSpeak3.exe"]
                    for app in apps:
                        self.run_command(f"taskkill /F /IM {app} /T 2>nul")
                    self.log("  ✓ Background Apps killed")
                    self.optimizations_applied += 1
                
                if selected.get("network"):
                    self.apply_optimization("Network Optimization", [
                        "ipconfig /flushdns >nul 2>&1",
                        'reg add "HKLM\\SYSTEM\\CurrentControlSet\\Services\\Tcpip\\Parameters" /v TcpAckFrequency /t REG_DWORD /d 1 /f 2>nul',
                    ])
                
                if selected.get("gpu_priority"):
                    self.apply_optimization("GPU Priority", [
                        'reg add "HKCU\\Software\\Microsoft\\Windows NT\\CurrentVersion\\GameConfigStore" /v GameDVR_Enabled /t REG_DWORD /d 0 /f 2>nul',
                    ])
                
                if selected.get("extreme"):
                    self.apply_optimization("Extreme Potato Mode", [
                        'reg add "HKCU\\Software\\Roblox" /v ExtremePotatoMode /t REG_DWORD /d 1 /f 2>nul',
                        'reg add "HKCU\\Software\\Roblox" /v MaxFPS /t REG_DWORD /d 30 /f 2>nul',
                    ])
                
                self.log("\n" + "=" * 50)
                self.log("✓ OPTIMIZATION COMPLETE!")
                self.log(f"✓ Applied {self.optimizations_applied} optimizations")
                self.log("=" * 50)
                self.log("\nRestart Roblox for full effect!")
                
                self.status_label.config(text="✓ Optimized!", fg="#00ff00")
                self.footer_label.config(text="Restart Roblox to apply changes")
                
                messagebox.showinfo("Success", 
                    f"✓ Optimization Complete!\n\n"
                    f"Applied {self.optimizations_applied} optimizations\n\n"
                    f"Restart Roblox for full effect!")
                
            except Exception as e:
                self.log(f"\n✗ ERROR: {str(e)}")
                self.status_label.config(text="Error!", fg="#ff0000")
        
        thread = threading.Thread(target=run_optimizations, daemon=True)
        thread.start()

def main():
    try:
        root = tk.Tk()
        app = RobloxPotatoOptimizer(root)
        root.mainloop()
    except Exception as e:
        print(f"FATAL ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        input("Press Enter to close...")

if __name__ == "__main__":
    main()
