import tkinter as tk
from tkinter import messagebox, ttk

class GWACalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("GWA Calculator")
        self.root.geometry("800x600")
        self.root.configure(bg="#5DADE2")
        
        self.subjects_data = []
        self.subject_entries = []
        
        # Create main container
        self.main_frame = tk.Frame(root, bg="#5DADE2")
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Header
        self.header = tk.Label(
            self.main_frame,
            text="LET'S CALCULATE YOUR GWA!!!",
            font=("Arial", 24, "bold"),
            bg="black",
            fg="white",
            pady=20
        )
        self.header.pack(fill=tk.X)
        
        # Initial setup frame
        self.setup_frame = tk.Frame(self.main_frame, bg="#5DADE2")
        self.setup_frame.pack(pady=30)
        
        tk.Label(
            self.setup_frame,
            text="How many subjects?",
            font=("Arial", 16),
            bg="#5DADE2",
            fg="white"
        ).pack()
        
        self.num_subjects_entry = tk.Entry(
            self.setup_frame,
            font=("Arial", 14),
            width=10,
            justify="center"
        )
        self.num_subjects_entry.pack(pady=10)
        
        tk.Button(
            self.setup_frame,
            text="Enter",
            font=("Arial", 12, "bold"),
            bg="#17A589",
            fg="white",
            padx=20,
            pady=10,
            command=self.create_subject_fields
        ).pack(pady=10)
        
        # Scrollable frame for subjects
        self.canvas_frame = tk.Frame(self.main_frame, bg="#5DADE2")
        
        self.canvas = tk.Canvas(self.canvas_frame, bg="#5DADE2", highlightthickness=0)
        self.scrollbar = ttk.Scrollbar(self.canvas_frame, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg="#5DADE2")
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="n")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
    def create_subject_fields(self):
        try:
            num_subjects = int(self.num_subjects_entry.get())
            if num_subjects <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid positive number!")
            return
        
        # Clear previous entries
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        self.subject_entries.clear()
        
        # Show canvas frame
        self.canvas_frame.pack(fill=tk.BOTH, expand=True, pady=20)
        self.canvas.pack(side="left", fill=tk.BOTH, expand=True)
        self.scrollbar.pack(side="right", fill="y")
        
        # Container for subjects
        subjects_container = tk.Frame(
            self.scrollable_frame,
            bg="#2E4053",
            padx=30,
            pady=30
        )
        subjects_container.pack(pady=20)
        
        tk.Label(
            subjects_container,
            text=f"Quantity of subjects: {num_subjects}",
            font=("Arial", 18, "bold"),
            bg="#2E4053",
            fg="white"
        ).pack(pady=10)
        
        # Create input fields for each subject
        for i in range(num_subjects):
            subject_frame = tk.Frame(
                subjects_container,
                bg="#17A589",
                padx=20,
                pady=15
            )
            subject_frame.pack(pady=10)
            
            tk.Label(
                subject_frame,
                text=f"Subject_{i+1}:",
                font=("Arial", 14, "bold"),
                bg="#17A589",
                fg="white"
            ).grid(row=0, column=0, columnspan=2, sticky="w", pady=5)
            
            # Subject name entry
            tk.Label(
                subject_frame,
                text="Subject Name: ",
                font=("Arial", 12),
                bg="#17A589",
                fg="white"
            ).grid(row=1, column=0, sticky="e", padx=5, pady=5)
            
            name_entry = tk.Entry(subject_frame, font=("Arial", 14), width=30)
            name_entry.grid(row=1, column=1, sticky="w", padx=5, pady=5)
            
            # Grade entry
            tk.Label(
                subject_frame,
                text="Input your Grade : ",
                font=("Arial", 12),
                bg="#17A589",
                fg="white"
            ).grid(row=2, column=0, sticky="e", padx=5, pady=5)
            
            grade_entry = tk.Entry(subject_frame, font=("Arial", 14), width=15)
            grade_entry.grid(row=2, column=1, sticky="w", padx=5, pady=5)
            
            # Units entry
            tk.Label(
                subject_frame,
                text="Units: ",
                font=("Arial", 12),
                bg="#17A589",
                fg="white"
            ).grid(row=3, column=0, sticky="e", padx=5, pady=5)
            
            units_entry = tk.Entry(subject_frame, font=("Arial", 14), width=15)
            units_entry.grid(row=3, column=1, sticky="w", padx=5, pady=5)
            
            self.subject_entries.append((name_entry, grade_entry, units_entry))
        
        # Calculate button
        tk.Button(
            subjects_container,
            text="Calculate",
            font=("Arial", 14, "bold"),
            bg="#17A589",
            fg="white",
            padx=30,
            pady=10,
            command=self.calculate_gwa
        ).pack(pady=20)
        
    def calculate_gwa(self):
        try:
            subjects_data = []
            total_grade_units = 0
            total_units = 0
            
            for i, (name_entry, grade_entry, units_entry) in enumerate(self.subject_entries):
                subject_name = name_entry.get().strip()
                if not subject_name:
                    subject_name = f"Subject_{i+1}"
                
                grade = float(grade_entry.get())
                units = float(units_entry.get())
                
                if grade <= 0 or units <= 0:
                    raise ValueError(f"Invalid values for Subject {i+1}")
                
                subjects_data.append({
                    'Subject': subject_name,
                    'Grade': grade,
                    'Units': units,
                    'Grade_x_Units': grade * units
                })
                
                total_grade_units += grade * units
                total_units += units
            
            gwa = total_grade_units / total_units
            
            # Show results
            self.show_results(subjects_data, gwa, total_units)
            
        except ValueError as e:
            messagebox.showerror("Invalid Input", "Please enter valid numbers for all grades and units!")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def show_results(self, subjects_data, gwa, total_units):
        # Create new window for results
        result_window = tk.Toplevel(self.root)
        result_window.title("GWA Results")
        result_window.geometry("800x600")
        result_window.configure(bg="#5DADE2")
        
        # Header
        tk.Label(
            result_window,
            text="LET'S CALCULATE YOUR GWA!!!",
            font=("Arial", 24, "bold"),
            bg="black",
            fg="white",
            pady=20
        ).pack(fill=tk.X)
        
        content_frame = tk.Frame(result_window, bg="#5DADE2")
        content_frame.pack(fill=tk.BOTH, expand=True, padx=50, pady=30)
        
        # Left side - Input summary
        left_frame = tk.Frame(content_frame, bg="#2E4053", padx=20, pady=20)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10)
        
        tk.Label(
            left_frame,
            text=f"Quantity of subjects: {len(subjects_data)}",
            font=("Arial", 16, "bold"),
            bg="#2E4053",
            fg="white"
        ).pack(anchor="w", pady=10)
        
        for subject in subjects_data:
            tk.Label(
                left_frame,
                text=f"{subject['Subject']}:",
                font=("Arial", 14, "bold"),
                bg="#2E4053",
                fg="white"
            ).pack(anchor="w", pady=5)
            
            tk.Label(
                left_frame,
                text=f"Input your Grade : {subject['Grade']}",
                font=("Arial", 12),
                bg="#2E4053",
                fg="white"
            ).pack(anchor="w", padx=20)
            
            tk.Label(
                left_frame,
                text=f"Units: {int(subject['Units'])}",
                font=("Arial", 12),
                bg="#2E4053",
                fg="white"
            ).pack(anchor="w", padx=20)
        
        # Right side - Results
        right_frame = tk.Frame(content_frame, bg="#2E4053", padx=20, pady=20)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10)
        
        tk.Label(
            right_frame,
            text="Your GWA is:",
            font=("Arial", 16, "bold"),
            bg="#2E4053",
            fg="white"
        ).pack(pady=20)
        
        tk.Label(
            right_frame,
            text=f"{gwa:.2f} 🎉",
            font=("Arial", 48, "bold"),
            bg="#2E4053",
            fg="white"
        ).pack(pady=20)
        
        # Dean's List qualification with individual grade check
        # Check if GWA is 2.00 or below AND no individual grade is above 2.50
        max_grade = max(subject['Grade'] for subject in subjects_data)
        DEANS_LIST_GWA_CUTOFF = 2.00
        DEANS_LIST_MAX_INDIVIDUAL_GRADE = 2.50
        
        if gwa <= DEANS_LIST_GWA_CUTOFF and max_grade <= DEANS_LIST_MAX_INDIVIDUAL_GRADE:
            qualification_text = "You're qualified for\nDean's List"
            qualification_color = "#28B463"
        elif gwa <= DEANS_LIST_GWA_CUTOFF and max_grade > DEANS_LIST_MAX_INDIVIDUAL_GRADE:
            qualification_text = f"Not qualified for Dean's List\n(Grade of {max_grade} exceeds {DEANS_LIST_MAX_INDIVIDUAL_GRADE})"
            qualification_color = "#E74C3C"
        else:
            qualification_text = "Keep working hard!\nYou can do better next time"
            qualification_color = "#E74C3C"
        
        tk.Label(
            right_frame,
            text=qualification_text,
            font=("Arial", 16, "bold"),
            bg="#2E4053",
            fg=qualification_color
        ).pack(pady=20)

if __name__ == "__main__":
    root = tk.Tk()
    app = GWACalculator(root)
    root.mainloop()