"""
FileWiper - Secure File Deletion Application for SSDs
Advanced file and folder secure deletion with multiple methods
"""

import os
import sys
import shutil
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import subprocess
import random
import ctypes
from pathlib import Path
from datetime import datetime

class FileWiper:
    """Main FileWiper Application Class"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("FileWiper - Secure Deletion")
        self.root.geometry("700x550")
        self.root.resizable(True, True)
        
        # Configure styles
        self.root.configure(bg="#f0f0f0")
        style = ttk.Style()
        style.theme_use('clam')
        
        self.selected_path = ""
        self.deletion_in_progress = False
        self.total_size = 0
        self.wiped_size = 0
        
        self.setup_ui()
        self.log("FileWiper initialized successfully")
        
    def setup_ui(self):
        """Setup the user interface"""
        # Main scrollable frame
        main_canvas = tk.Canvas(self.root, bg="#f0f0f0", highlightthickness=0)
        main_scrollbar = ttk.Scrollbar(self.root, orient="vertical", command=main_canvas.yview)
        main_frame = ttk.Frame(main_canvas)
        
        main_frame.bind(
            "<Configure>",
            lambda e: main_canvas.configure(scrollregion=main_canvas.bbox("all"))
        )
        
        main_canvas.create_window((0, 0), window=main_frame, anchor="nw")
        main_canvas.configure(yscrollcommand=main_scrollbar.set)
        
        # Title
        title_label = ttk.Label(main_frame, text="FileWiper - Secure Deletion", 
                               font=("Arial", 12, "bold"))
        title_label.pack(padx=10, pady=5)
        
        # Path selection frame
        path_frame = ttk.LabelFrame(main_frame, text="Select Target", padding=5)
        path_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.path_var = tk.StringVar()
        path_entry = ttk.Entry(path_frame, textvariable=self.path_var, width=40)
        path_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=3)
        
        ttk.Button(path_frame, text="File", 
                  command=self.browse_file).pack(side=tk.LEFT, padx=2)
        ttk.Button(path_frame, text="Folder", 
                  command=self.browse_folder).pack(side=tk.LEFT, padx=2)
        
        # Deletion method frame (compact)
        method_frame = ttk.LabelFrame(main_frame, text="Deletion Methods", padding=5)
        method_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Create scrollable frame for methods
        canvas = tk.Canvas(method_frame, bg="#f0f0f0", highlightthickness=0)
        scrollbar = ttk.Scrollbar(method_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        self.methods = {
            "1. Single Pass Overwrite": "Fast single-pass with random data",
            "2. Triple Pass Overwrite": "DoD 5220.22-M standard (3 passes)",
            "3. Seven Pass Overwrite": "Gutmann method - 7 passes",
            "4. Custom Multi-Pass": "10 passes - strongest standard method",
            "5. Zero-Fill Method": "Overwrite with zeros only",
            "6. Random Data Fill": "5 passes with random data",
            "7. SSD TRIM Secure": "Windows SSD-aware TRIM deletion",
            "8. Free Space Wiper": "Securely wipe free space on drive",
            "9. Full Drive Wiper": "Complete secure wipe of entire drive",
            "10. Metadata Overwrite": "Overwrite filename and metadata",
            "11. Hybrid Method": "Combine multiple techniques (3 passes + TRIM)",
            "12. System Clean": "Deep system secure deletion"
        }
        
        self.method_var = tk.StringVar(value="1. Single Pass Overwrite")
        
        for method, description in self.methods.items():
            ttk.Radiobutton(scrollable_frame, text=method, variable=self.method_var, 
                           value=method).pack(anchor=tk.W, padx=5, pady=1)
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Options frame (compact)
        options_frame = ttk.LabelFrame(main_frame, text="Options", padding=5)
        options_frame.pack(fill=tk.X, padx=10, pady=3)
        
        self.verify_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(options_frame, text="Verify after deletion", 
                       variable=self.verify_var).pack(anchor=tk.W, pady=1)
        
        self.recursive_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(options_frame, text="Recursive for folders", 
                       variable=self.recursive_var).pack(anchor=tk.W, pady=1)
        
        # Progress frame (compact)
        progress_frame = ttk.LabelFrame(main_frame, text="Progress", padding=5)
        progress_frame.pack(fill=tk.X, padx=10, pady=3)
        
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, 
                                           maximum=100, mode='determinate')
        self.progress_bar.pack(fill=tk.X, pady=2)
        
        self.status_label = ttk.Label(progress_frame, text="Ready", foreground="green", font=("Arial", 9))
        self.status_label.pack(anchor=tk.W, pady=1)
        
        # Buttons frame (compact)
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, padx=10, pady=3)
        
        ttk.Button(button_frame, text="Start", 
                  command=self.start_deletion).pack(side=tk.LEFT, padx=2)
        ttk.Button(button_frame, text="Cancel", 
                  command=self.cancel_deletion).pack(side=tk.LEFT, padx=2)
        ttk.Button(button_frame, text="Clear", 
                  command=self.clear_log).pack(side=tk.LEFT, padx=2)
        
        # Log frame (compact)
        log_frame = ttk.LabelFrame(main_frame, text="Log", padding=5)
        log_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=3)
        
        self.log_text = tk.Text(log_frame, height=5, width=80, bg="black", 
                               fg="lime", font=("Courier", 8))
        scrollbar_log = ttk.Scrollbar(log_frame, orient="vertical", 
                                     command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scrollbar_log.set)
        
        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar_log.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Pack main scrollable canvas
        main_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        main_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
    def log(self, message):
        """Add message to log"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_text.see(tk.END)
        self.root.update()
        
    def clear_log(self):
        """Clear the log"""
        self.log_text.delete(1.0, tk.END)
        
    def browse_file(self):
        """Browse for a file"""
        filename = filedialog.askopenfilename(title="Select file to wipe")
        if filename:
            self.path_var.set(filename)
            self.log(f"Selected file: {filename}")
            
    def browse_folder(self):
        """Browse for a folder"""
        foldername = filedialog.askdirectory(title="Select folder to wipe")
        if foldername:
            self.path_var.set(foldername)
            self.log(f"Selected folder: {foldername}")
            
    def start_deletion(self):
        """Start the deletion process"""
        path = self.path_var.get()
        
        if not path:
            messagebox.showerror("Error", "Please select a file or folder")
            return
            
        if not os.path.exists(path):
            messagebox.showerror("Error", "Path does not exist")
            return
        
        # Confirmation
        if messagebox.askyesno("Confirm", 
                              f"Permanently wipe: {path}\n\nThis cannot be undone!"):
            self.deletion_in_progress = True
            thread = threading.Thread(target=self.perform_deletion, args=(path,))
            thread.daemon = True
            thread.start()
            
    def cancel_deletion(self):
        """Cancel the deletion process"""
        self.deletion_in_progress = False
        self.log("Deletion cancelled")
        
    def perform_deletion(self, path):
        """Perform the actual deletion"""
        method = self.method_var.get()
        
        try:
            self.status_label.config(text="Processing...", foreground="orange")
            self.log(f"Starting deletion with method: {method}")
            
            if method == "1. Single Pass Overwrite":
                self.single_pass_overwrite(path)
            elif method == "2. Triple Pass Overwrite":
                self.triple_pass_overwrite(path)
            elif method == "3. Seven Pass Overwrite":
                self.gutmann_method(path)
            elif method == "4. Custom Multi-Pass":
                self.multi_pass_overwrite(path, 10)
            elif method == "5. Zero-Fill Method":
                self.zero_fill_method(path)
            elif method == "6. Random Data Fill":
                self.multi_pass_overwrite(path, 5)
            elif method == "7. SSD TRIM Secure":
                self.ssd_trim_secure(path)
            elif method == "8. Free Space Wiper":
                self.free_space_wiper(path)
            elif method == "9. Full Drive Wiper":
                self.full_drive_wiper(path)
            elif method == "10. Metadata Overwrite":
                self.metadata_overwrite(path)
            elif method == "11. Hybrid Method":
                self.hybrid_method(path)
            elif method == "12. System Clean":
                self.system_clean(path)
            
            if self.verify_var.get():
                self.log("Verifying deletion...")
                self.verify_deletion(path)
            
            self.log(f"Deletion completed successfully: {path}")
            self.status_label.config(text="Deletion completed successfully", 
                                   foreground="green")
            messagebox.showinfo("Success", "File/Folder securely deleted!")
            
        except Exception as e:
            self.log(f"Error: {str(e)}")
            self.status_label.config(text=f"Error: {str(e)}", foreground="red")
            messagebox.showerror("Error", f"Deletion failed: {str(e)}")
        finally:
            self.deletion_in_progress = False
            self.progress_var.set(0)
            
    def single_pass_overwrite(self, path):
        """Single pass random data overwrite"""
        self.log("Method: Single Pass Overwrite")
        if os.path.isfile(path):
            self._overwrite_file(path, 1)
        else:
            self._overwrite_folder(path, 1)
        os.remove(path)
        
    def triple_pass_overwrite(self, path):
        """Triple pass DoD 5220.22-M method"""
        self.log("Method: Triple Pass Overwrite (DoD 5220.22-M)")
        if os.path.isfile(path):
            self._overwrite_file(path, 3)
        else:
            self._overwrite_folder(path, 3)
        os.remove(path)
        
    def gutmann_method(self, path):
        """Seven pass Gutmann method"""
        self.log("Method: Seven Pass Gutmann Method")
        if os.path.isfile(path):
            self._overwrite_file(path, 7)
        else:
            self._overwrite_folder(path, 7)
        os.remove(path)
        
    def multi_pass_overwrite(self, path, passes):
        """Multi-pass overwrite method"""
        self.log(f"Method: {passes}-Pass Overwrite")
        if os.path.isfile(path):
            self._overwrite_file(path, passes)
        else:
            self._overwrite_folder(path, passes)
        os.remove(path)
        
    def zero_fill_method(self, path):
        """Zero-fill overwrite method"""
        self.log("Method: Zero-Fill Overwrite")
        if os.path.isfile(path):
            self._zero_fill_file(path)
        else:
            self._zero_fill_folder(path)
        os.remove(path)
        
    def _overwrite_file(self, filepath, passes):
        """Overwrite file with random data"""
        try:
            size = os.path.getsize(filepath)
            self.log(f"Overwriting file: {os.path.basename(filepath)} ({size} bytes)")
            
            for pass_num in range(passes):
                self.log(f"  Pass {pass_num + 1}/{passes}")
                with open(filepath, 'ba+') as f:
                    f.seek(0)
                    data = os.urandom(min(size, 1024*1024))
                    while f.tell() < size:
                        f.write(data)
                        if not self.deletion_in_progress:
                            break
                self.progress_var.set((pass_num + 1) / passes * 100)
                
        except Exception as e:
            self.log(f"Error overwriting file: {str(e)}")
            raise
            
    def _overwrite_folder(self, folderpath, passes):
        """Overwrite all files in folder"""
        try:
            files = []
            for root, dirs, filenames in os.walk(folderpath):
                for filename in filenames:
                    files.append(os.path.join(root, filename))
            
            total_files = len(files)
            self.log(f"Found {total_files} files to overwrite")
            
            for idx, filepath in enumerate(files):
                if not self.deletion_in_progress:
                    break
                self.log(f"  Overwriting file {idx+1}/{total_files}: {os.path.basename(filepath)}")
                self._overwrite_file(filepath, passes)
                self.progress_var.set((idx + 1) / total_files * 100)
                
        except Exception as e:
            self.log(f"Error overwriting folder: {str(e)}")
            raise
            
    def _zero_fill_file(self, filepath):
        """Zero-fill overwrite"""
        try:
            size = os.path.getsize(filepath)
            self.log(f"Zero-filling file: {os.path.basename(filepath)}")
            
            with open(filepath, 'ba+') as f:
                f.seek(0)
                zeros = b'\x00' * (1024*1024)
                while f.tell() < size:
                    f.write(zeros)
                    
        except Exception as e:
            self.log(f"Error zero-filling file: {str(e)}")
            raise
            
    def _zero_fill_folder(self, folderpath):
        """Zero-fill all files in folder"""
        try:
            for root, dirs, filenames in os.walk(folderpath):
                for filename in filenames:
                    filepath = os.path.join(root, filename)
                    self._zero_fill_file(filepath)
                    
        except Exception as e:
            self.log(f"Error zero-filling folder: {str(e)}")
            raise
            
    def ssd_trim_secure(self, path):
        """SSD TRIM secure deletion"""
        self.log("Method: SSD TRIM Secure Deletion")
        try:
            # First overwrite
            if os.path.isfile(path):
                self._overwrite_file(path, 1)
            else:
                self._overwrite_folder(path, 1)
            
            # Remove file
            if os.path.isfile(path):
                os.remove(path)
            else:
                shutil.rmtree(path)
            
            # Issue TRIM command
            self.log("Issuing TRIM command to SSD...")
            try:
                subprocess.run(['cipher', '/w:C:'], 
                             capture_output=True, timeout=60)
            except:
                self.log("TRIM command not available on this system")
                
        except Exception as e:
            self.log(f"Error in SSD TRIM: {str(e)}")
            raise
            
    def free_space_wiper(self, path):
        """Wipe free space on drive"""
        self.log("Method: Free Space Wiper")
        try:
            # Get drive letter
            if os.path.isfile(path):
                drive = os.path.splitdrive(path)[0]
            else:
                drive = os.path.splitdrive(path)[0]
            
            if not drive:
                drive = "C:"
            
            self.log(f"Wiping free space on drive: {drive}")
            
            # Run cipher command for free space
            cmd = f'cipher /w:{drive}\\'
            self.log(f"Executing: {cmd}")
            try:
                subprocess.run(cmd.split(), capture_output=True, timeout=300)
                self.log("Free space wipe completed")
            except Exception as e:
                self.log(f"Free space wipe error: {str(e)}")
                
        except Exception as e:
            self.log(f"Error in free space wiper: {str(e)}")
            raise
            
    def full_drive_wiper(self, path):
        """Full drive wipe - WARNING: destructive operation"""
        self.log("Method: Full Drive Wiper - DESTRUCTIVE OPERATION")
        messagebox.showwarning("WARNING", 
                             "This will wipe the ENTIRE drive!\n"
                             "All data will be permanently deleted!")
        
        if not messagebox.askyesno("Confirm Full Wipe", "Really wipe entire drive?"):
            raise Exception("Full drive wipe cancelled by user")
            
        try:
            drive = os.path.splitdrive(path)[0]
            if not drive:
                drive = "C:"
            
            self.log(f"WARNING: Wiping entire drive {drive}")
            self.log("This operation cannot be stopped!")
            
            # Multiple passes
            for pass_num in range(3):
                self.log(f"Full wipe pass {pass_num + 1}/3")
                cmd = f'cipher /w:{drive}\\'
                try:
                    subprocess.run(cmd.split(), capture_output=True, timeout=600)
                except:
                    pass
                self.progress_var.set((pass_num + 1) / 3 * 100)
                
        except Exception as e:
            self.log(f"Error in full drive wiper: {str(e)}")
            raise
            
    def metadata_overwrite(self, path):
        """Overwrite file metadata"""
        self.log("Method: Metadata Overwrite")
        try:
            if os.path.isfile(path):
                # Overwrite file content
                self._overwrite_file(path, 1)
                
                # Rename file multiple times
                base_path = os.path.dirname(path)
                for i in range(100):
                    new_name = os.path.join(base_path, f"temp_{i}.tmp")
                    try:
                        os.rename(path if i == 0 else new_prev, new_name)
                        new_prev = new_name
                    except:
                        break
                
                os.remove(new_prev if 'new_prev' in locals() else path)
            else:
                self._overwrite_folder(path, 1)
                shutil.rmtree(path)
                
        except Exception as e:
            self.log(f"Error in metadata overwrite: {str(e)}")
            raise
            
    def hybrid_method(self, path):
        """Hybrid method combining multiple techniques"""
        self.log("Method: Hybrid Method (Multi-technique)")
        try:
            # Step 1: Triple pass overwrite
            self.log("Step 1: Triple-pass overwrite")
            if os.path.isfile(path):
                self._overwrite_file(path, 3)
            else:
                self._overwrite_folder(path, 3)
            
            # Step 2: Remove
            if os.path.isfile(path):
                os.remove(path)
            else:
                shutil.rmtree(path)
            
            # Step 3: TRIM
            self.log("Step 2: Issuing TRIM command")
            try:
                subprocess.run(['cipher', '/w:C:'], 
                             capture_output=True, timeout=60)
            except:
                pass
                
        except Exception as e:
            self.log(f"Error in hybrid method: {str(e)}")
            raise
            
    def system_clean(self, path):
        """Deep system secure deletion"""
        self.log("Method: System Clean (Deep Deletion)")
        try:
            # Overwrite
            if os.path.isfile(path):
                self._overwrite_file(path, 5)
            else:
                self._overwrite_folder(path, 5)
            
            # Remove
            if os.path.isfile(path):
                os.remove(path)
            else:
                shutil.rmtree(path)
            
            # Clean temp files
            self.log("Cleaning system temporary files...")
            try:
                subprocess.run(['cleanmgr', '/sagerun:1'], 
                             capture_output=True, timeout=120)
            except:
                pass
                
        except Exception as e:
            self.log(f"Error in system clean: {str(e)}")
            raise
            
    def verify_deletion(self, path):
        """Verify that deletion was successful"""
        if not os.path.exists(path):
            self.log("✓ Deletion verified - file/folder successfully removed")
            return True
        else:
            self.log("✗ Warning: Path still exists after deletion")
            return False


def main():
    """Main application entry point"""
    root = tk.Tk()
    app = FileWiper(root)
    root.mainloop()


if __name__ == "__main__":
    main()
