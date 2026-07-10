"""Payroll Management System - a standalone Tkinter/ttk desktop application."""

import csv
import os
import tkinter as tk
from datetime import datetime
from tkinter import filedialog, messagebox, ttk


class PayrollSystem:
    """Create and manage the Payroll Management System interface and records."""

    # Salary labels and their applicable regular-hour multipliers.
    SALARY_TYPES = {
        "Regular Day": 1.00,
        "Night Differential": 1.10,
        "Overtime": 1.25,
        "Night Diff + Overtime": 1.375,
        "Rest Day": 1.30,
        "OT (Rest Day)": 1.69,
        "Night Diff (Rest Day)": 1.43,
        "OT + Night Diff (Rest Day)": 1.859,
        "Special Holiday": 1.30,
        "OT (Special Holiday)": 1.69,
        "ND (Special Holiday)": 1.43,
        "OT + ND (Special Holiday)": 1.859,
        "Regular Holiday": 2.00,
        "OT (Regular Holiday)": 2.60,
        "ND (Regular Holiday)": 2.20,
        "OT + ND (Regular Holiday)": 2.86,
        "Special Holiday + Rest Day": 1.50,
        "OT (Special Holiday + Rest Day)": 1.95,
        "ND (Special Holiday + Rest Day)": 1.65,
        "OT + ND (Special Holiday + Rest Day)": 2.145,
        "Regular Holiday + Rest Day": 2.60,
        "OT (Regular Holiday + Rest Day)": 3.38,
        "ND (Regular Holiday + Rest Day)": 2.86,
        "OT + ND (Regular Holiday + Rest Day)": 3.718,
        "Double Holiday": 3.00,
        "OT (Double Holiday)": 3.90,
        "ND (Double Holiday)": 3.30,
        "OT + ND (Double Holiday)": 4.29,
        "Double Holiday + Rest Day": 3.90,
        "OT (Double Holiday + Rest Day)": 5.07,
        "ND (Double Holiday + Rest Day)": 4.29,
        "OT + ND (Double Holiday + Rest Day)": 5.577,
    }

    CSV_FIELDS = [
        "Employee Name", "Employee ID", "Department", "Position", "Salary Type",
        "Gross Salary", "Total Deduction", "Net Salary",
    ]

    def __init__(self, root):
        """Set application state, style, variables, and widgets."""
        self.root = root
        self.root.title("Payroll Management System")
        self.root.geometry("1100x750")
        self.root.minsize(1000, 680)
        self.root.configure(bg="#eaf3fb")

        self.current_payroll = None
        self.csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "payroll_records.csv")
        self._create_variables()
        self._configure_style()
        self._build_interface()

    # ------------------------------------------------------------------
    # Application setup and interface
    # ------------------------------------------------------------------
    def _create_variables(self):
        """Create Tk variables used by all entry and result fields."""
        self.name_var = tk.StringVar()
        self.id_var = tk.StringVar()
        self.department_var = tk.StringVar()
        self.position_var = tk.StringVar()
        self.hourly_rate_var = tk.StringVar()
        self.regular_hours_var = tk.StringVar()
        self.overtime_hours_var = tk.StringVar()
        self.salary_type_var = tk.StringVar(value="Regular Day")

        self.result_vars = {
            "gross": tk.StringVar(value="₱0.00"),
            "pagibig": tk.StringVar(value="₱0.00"),
            "gsis": tk.StringVar(value="₱0.00"),
            "philhealth": tk.StringVar(value="₱0.00"),
            "tax": tk.StringVar(value="₱0.00"),
            "total": tk.StringVar(value="₱0.00"),
            "net": tk.StringVar(value="₱0.00"),
        }
        self.status_var = tk.StringVar(value="Ready. Enter employee and payroll details.")

    def _configure_style(self):
        """Define a clean blue ttk theme for the application."""
        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure("TFrame", background="#eaf3fb")
        style.configure("Card.TFrame", background="white")
        style.configure("Title.TLabel", background="#0b4f8a", foreground="white", font=("Segoe UI", 22, "bold"))
        style.configure("Subtitle.TLabel", background="#0b4f8a", foreground="#d9edff", font=("Segoe UI", 10))
        style.configure("Section.TLabel", background="white", foreground="#0b4f8a", font=("Segoe UI", 12, "bold"))
        style.configure("TLabel", background="#eaf3fb", foreground="#17324d", font=("Segoe UI", 10))
        style.configure("Card.TLabel", background="white", foreground="#17324d", font=("Segoe UI", 10))
        style.configure("Result.TLabel", background="white", foreground="#17324d", font=("Segoe UI", 10))
        style.configure("ResultValue.TLabel", background="white", foreground="#0b4f8a", font=("Segoe UI", 11, "bold"))
        style.configure("NetLabel.TLabel", background="#e4f4ea", foreground="#126b3e", font=("Segoe UI", 12, "bold"))
        style.configure("NetValue.TLabel", background="#e4f4ea", foreground="#126b3e", font=("Segoe UI", 15, "bold"))
        style.configure("TEntry", padding=7, fieldbackground="white")
        style.configure("TCombobox", padding=6)
        style.configure("Primary.TButton", background="#0b6db7", foreground="white", font=("Segoe UI", 10, "bold"), padding=(12, 8))
        style.map("Primary.TButton", background=[("active", "#075a99")])
        style.configure("Secondary.TButton", background="#d9eaf8", foreground="#0b4f8a", font=("Segoe UI", 10), padding=(10, 8))
        style.map("Secondary.TButton", background=[("active", "#bfdcf2")])
        style.configure("Danger.TButton", background="#c94040", foreground="white", font=("Segoe UI", 10, "bold"), padding=(10, 8))
        style.map("Danger.TButton", background=[("active", "#a92f2f")])
        style.configure("Treeview", font=("Segoe UI", 9), rowheight=28, background="white", fieldbackground="white")
        style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"), background="#0b6db7", foreground="white")
        style.map("Treeview", background=[("selected", "#b9ddf5")], foreground=[("selected", "#17324d")])

    def _build_interface(self):
        """Build the header, data entry cards, summary card, and action buttons."""
        header = ttk.Frame(self.root, style="Card.TFrame")
        header.pack(fill="x")
        header.configure(style="TFrame")
        # The header uses a native Tk frame to retain the blue background across themes.
        blue_header = tk.Frame(self.root, bg="#0b4f8a", height=92)
        blue_header.place(x=0, y=0, relwidth=1)
        ttk.Label(blue_header, text="PAYROLL MANAGEMENT SYSTEM", style="Title.TLabel").pack(anchor="w", padx=28, pady=(17, 0))
        ttk.Label(blue_header, text="Employee compensation calculator and payroll record manager", style="Subtitle.TLabel").pack(anchor="w", padx=30, pady=(0, 14))

        container = ttk.Frame(self.root, padding=(22, 112, 22, 12))
        container.pack(fill="both", expand=True)
        container.columnconfigure(0, weight=3)
        container.columnconfigure(1, weight=2)
        container.rowconfigure(0, weight=1)

        left = ttk.Frame(container, style="Card.TFrame", padding=18)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 12))
        right = ttk.Frame(container, style="Card.TFrame", padding=18)
        right.grid(row=0, column=1, sticky="nsew")
        self._build_input_card(left)
        self._build_summary_card(right)

        button_bar = ttk.Frame(container)
        button_bar.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(12, 0))
        for column in range(8):
            button_bar.columnconfigure(column, weight=1)
        buttons = [
            ("Compute Payroll", self.calculate_payroll, "Primary.TButton"),
            ("Generate Payslip", self.generate_payslip, "Secondary.TButton"),
            ("Save CSV", self.save_csv, "Secondary.TButton"),
            ("Load CSV", self.load_csv, "Secondary.TButton"),
            ("Search Employee", self.search_employee, "Secondary.TButton"),
            ("Clear", self.clear_fields, "Secondary.TButton"),
            ("Exit", self.exit_application, "Danger.TButton"),
        ]
        for column, (label, command, style) in enumerate(buttons):
            ttk.Button(button_bar, text=label, command=command, style=style).grid(row=0, column=column, padx=3, sticky="ew")
        ttk.Label(container, textvariable=self.status_var).grid(row=2, column=0, columnspan=2, sticky="w", pady=(9, 0))

    def _build_input_card(self, parent):
        """Create employee and payroll data-entry controls."""
        parent.columnconfigure(0, weight=1)
        parent.columnconfigure(1, weight=1)
        ttk.Label(parent, text="EMPLOYEE INFORMATION", style="Section.TLabel").grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))
        fields = [
            ("Employee Name", self.name_var), ("Employee ID", self.id_var),
            ("Department", self.department_var), ("Position", self.position_var),
        ]
        for index, (label, variable) in enumerate(fields):
            row, column = 1 + (index // 2) * 2, index % 2
            ttk.Label(parent, text=label, style="Card.TLabel").grid(row=row, column=column, sticky="w", padx=(0 if column == 0 else 10, 0), pady=(4, 2))
            ttk.Entry(parent, textvariable=variable).grid(row=row + 1, column=column, sticky="ew", padx=(0 if column == 0 else 10, 0), pady=(0, 8))

        ttk.Separator(parent).grid(row=5, column=0, columnspan=2, sticky="ew", pady=12)
        ttk.Label(parent, text="PAYROLL INFORMATION", style="Section.TLabel").grid(row=6, column=0, columnspan=2, sticky="w", pady=(0, 10))
        pay_fields = [
            ("Hourly Rate (₱)", self.hourly_rate_var), ("Regular Hours", self.regular_hours_var),
            ("Overtime Hours", self.overtime_hours_var),
        ]
        for index, (label, variable) in enumerate(pay_fields):
            row, column = 7 + (index // 2) * 2, index % 2
            ttk.Label(parent, text=label, style="Card.TLabel").grid(row=row, column=column, sticky="w", padx=(0 if column == 0 else 10, 0), pady=(4, 2))
            ttk.Entry(parent, textvariable=variable).grid(row=row + 1, column=column, sticky="ew", padx=(0 if column == 0 else 10, 0), pady=(0, 8))

        ttk.Label(parent, text="Salary Type / Pay Condition", style="Card.TLabel").grid(row=11, column=0, columnspan=2, sticky="w", pady=(5, 2))
        self.salary_combo = ttk.Combobox(parent, textvariable=self.salary_type_var, values=list(self.SALARY_TYPES), state="readonly")
        self.salary_combo.grid(row=12, column=0, columnspan=2, sticky="ew")
        self.multiplier_label = ttk.Label(parent, text="Multiplier: 1.000", style="Card.TLabel")
        self.multiplier_label.grid(row=13, column=0, columnspan=2, sticky="w", pady=(7, 0))
        self.salary_combo.bind("<<ComboboxSelected>>", self._update_multiplier_label)

    def _build_summary_card(self, parent):
        """Create calculated payroll results display."""
        parent.columnconfigure(1, weight=1)
        ttk.Label(parent, text="PAYROLL SUMMARY", style="Section.TLabel").grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 12))
        rows = [
            ("Gross Salary", "gross"), ("Pag-IBIG", "pagibig"), ("GSIS (9%)", "gsis"),
            ("PhilHealth", "philhealth"), ("Income Tax", "tax"), ("Total Deduction", "total"),
        ]
        for row, (label, key) in enumerate(rows, 1):
            ttk.Label(parent, text=label, style="Result.TLabel").grid(row=row, column=0, sticky="w", pady=8)
            ttk.Label(parent, textvariable=self.result_vars[key], style="ResultValue.TLabel").grid(row=row, column=1, sticky="e", pady=8)
            if key in ("gross", "total"):
                ttk.Separator(parent).grid(row=row, column=0, columnspan=2, sticky="ew", pady=(28, 0))
        net_frame = ttk.Frame(parent, style="Card.TFrame")
        net_frame.grid(row=8, column=0, columnspan=2, sticky="ew", pady=(22, 0))
        net_frame.columnconfigure(1, weight=1)
        ttk.Label(net_frame, text="NET SALARY", style="NetLabel.TLabel").grid(row=0, column=0, sticky="w", padx=12, pady=12)
        ttk.Label(net_frame, textvariable=self.result_vars["net"], style="NetValue.TLabel").grid(row=0, column=1, sticky="e", padx=12, pady=12)
        ttk.Label(parent, text="Formula: Regular Pay + Overtime Pay\nOvertime Pay = OT Hours × Rate × 1.25", style="Card.TLabel").grid(row=9, column=0, columnspan=2, sticky="w", pady=(23, 0))

    # ------------------------------------------------------------------
    # Payroll calculations
    # ------------------------------------------------------------------
    def _update_multiplier_label(self, _event=None):
        """Show the multiplier for the currently selected salary type."""
        multiplier = self.SALARY_TYPES[self.salary_type_var.get()]
        self.multiplier_label.configure(text=f"Multiplier: {multiplier:.3f}")

    def _read_and_validate_fields(self):
        """Validate required fields and return clean data with numeric payroll values."""
        text_fields = {
            "Employee Name": self.name_var.get().strip(), "Employee ID": self.id_var.get().strip(),
            "Department": self.department_var.get().strip(), "Position": self.position_var.get().strip(),
        }
        missing = [name for name, value in text_fields.items() if not value]
        if missing:
            raise ValueError("Please complete all employee information fields.\nMissing: " + ", ".join(missing))
        numeric_values = {}
        for label, variable in (("Hourly Rate", self.hourly_rate_var), ("Regular Hours", self.regular_hours_var), ("Overtime Hours", self.overtime_hours_var)):
            raw = variable.get().strip()
            if not raw:
                raise ValueError(f"{label} is required.")
            try:
                numeric_values[label] = float(raw)
            except ValueError as error:
                raise ValueError(f"{label} must be a valid numeric value.") from error
            if numeric_values[label] < 0:
                raise ValueError(f"{label} cannot be negative.")
        return text_fields, numeric_values

    def calculate_payroll(self, show_message=True):
        """Calculate all compensation and deduction values from the entered data."""
        try:
            employee, values = self._read_and_validate_fields()
            rate, regular_hours, overtime_hours = values["Hourly Rate"], values["Regular Hours"], values["Overtime Hours"]
            salary_type = self.salary_type_var.get()
            multiplier = self.SALARY_TYPES[salary_type]
            regular_pay = regular_hours * rate * multiplier
            overtime_pay = overtime_hours * rate * 1.25
            gross = regular_pay + overtime_pay
            pagibig = self.calculate_pagibig(gross)
            gsis = self.calculate_gsis(gross)
            philhealth = self.calculate_philhealth(gross)
            income_tax = self.calculate_tax(gross)
            total = pagibig + gsis + philhealth + income_tax
            net = gross - total
            self.current_payroll = {**employee, "Hourly Rate": rate, "Regular Hours": regular_hours,
                "Overtime Hours": overtime_hours, "Salary Type": salary_type, "Multiplier": multiplier,
                "Regular Pay": regular_pay, "Overtime Pay": overtime_pay, "Gross Salary": gross,
                "Pag-IBIG": pagibig, "GSIS": gsis, "PhilHealth": philhealth, "Income Tax": income_tax,
                "Total Deduction": total, "Net Salary": net}
            self._update_result_display()
            self.status_var.set(f"Payroll computed for {employee['Employee Name']}.")
            if show_message:
                messagebox.showinfo("Payroll Computed", "Payroll calculation completed successfully.")
            return True
        except ValueError as error:
            messagebox.showerror("Input Error", str(error))
            return False

    def calculate_pagibig(self, gross_salary):
        """Return the employee Pag-IBIG deduction based on gross salary."""
        if gross_salary <= 1500:
            return gross_salary * 0.01
        if gross_salary <= 10000:
            return gross_salary * 0.02
        return 200.00

    def calculate_gsis(self, gross_salary):
        """Return the 9 percent employee GSIS share."""
        return gross_salary * 0.09

    def calculate_philhealth(self, gross_salary):
        """Return half of the 5 percent PhilHealth premium."""
        return (gross_salary * 0.05) / 2

    def calculate_tax(self, monthly_gross):
        """Calculate annual tax by bracket and convert it to a monthly deduction."""
        annual = monthly_gross * 12
        if annual <= 250000:
            annual_tax = 0
        elif annual <= 400000:
            annual_tax = (annual - 250000) * 0.15
        elif annual <= 800000:
            annual_tax = 22500 + (annual - 400000) * 0.20
        elif annual <= 2000000:
            annual_tax = 102500 + (annual - 800000) * 0.25
        elif annual <= 8000000:
            annual_tax = 402500 + (annual - 2000000) * 0.30
        else:
            annual_tax = 2202500 + (annual - 8000000) * 0.35
        return annual_tax / 12

    def _update_result_display(self):
        """Place the current calculation values into the summary labels."""
        mapping = {"gross": "Gross Salary", "pagibig": "Pag-IBIG", "gsis": "GSIS", "philhealth": "PhilHealth", "tax": "Income Tax", "total": "Total Deduction", "net": "Net Salary"}
        for key, field in mapping.items():
            self.result_vars[key].set(self._money(self.current_payroll[field]))

    @staticmethod
    def _money(amount):
        """Format a number as Philippine peso currency."""
        return f"₱{amount:,.2f}"

    # ------------------------------------------------------------------
    # CSV records and employee lookup
    # ------------------------------------------------------------------
    def save_csv(self):
        """Append the computed payroll record to a CSV file using DictWriter."""
        if self.current_payroll is None and not self.calculate_payroll(show_message=False):
            return
        record = {field: self.current_payroll[field] for field in self.CSV_FIELDS}
        record["Gross Salary"] = f"{record['Gross Salary']:.2f}"
        record["Total Deduction"] = f"{record['Total Deduction']:.2f}"
        record["Net Salary"] = f"{record['Net Salary']:.2f}"
        try:
            file_exists = os.path.exists(self.csv_path) and os.path.getsize(self.csv_path) > 0
            with open(self.csv_path, "a", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=self.CSV_FIELDS)
                if not file_exists:
                    writer.writeheader()
                writer.writerow(record)
            self.status_var.set(f"Record saved to {os.path.basename(self.csv_path)}.")
            messagebox.showinfo("CSV Saved", f"Payroll record saved successfully.\n\n{self.csv_path}")
        except OSError as error:
            messagebox.showerror("Save Error", f"Could not save the CSV file.\n{error}")

    def load_csv(self):
        """Show records from a selected or default payroll CSV in a table window."""
        path = filedialog.askopenfilename(title="Load Payroll CSV", initialdir=os.path.dirname(self.csv_path), filetypes=[("CSV files", "*.csv"), ("All files", "*.*")])
        if not path:
            return
        try:
            with open(path, "r", newline="", encoding="utf-8-sig") as file:
                records = list(csv.DictReader(file))
            if not records:
                messagebox.showinfo("Load CSV", "The selected CSV file has no payroll records.")
                return
            self._show_records_window(records, f"Payroll Records - {os.path.basename(path)}")
            self.status_var.set(f"Loaded {len(records)} payroll record(s).")
        except (OSError, csv.Error) as error:
            messagebox.showerror("Load Error", f"Could not read the selected CSV file.\n{error}")

    def search_employee(self):
        """Find employee records by name or employee ID in the default CSV file."""
        query = self.id_var.get().strip() or self.name_var.get().strip()
        if not query:
            messagebox.showerror("Search Employee", "Enter an Employee ID or Employee Name before searching.")
            return
        if not os.path.exists(self.csv_path):
            messagebox.showinfo("Search Employee", "No saved payroll records were found yet.")
            return
        try:
            with open(self.csv_path, "r", newline="", encoding="utf-8-sig") as file:
                matches = [row for row in csv.DictReader(file) if query.lower() in row.get("Employee ID", "").lower() or query.lower() in row.get("Employee Name", "").lower()]
            if matches:
                self._show_records_window(matches, f"Search Results: {query}")
                self.status_var.set(f"Found {len(matches)} matching employee record(s).")
            else:
                messagebox.showinfo("Search Employee", f"No saved employee records match '{query}'.")
        except (OSError, csv.Error) as error:
            messagebox.showerror("Search Error", f"Could not search payroll records.\n{error}")

    def _show_records_window(self, records, title):
        """Open a Toplevel window containing CSV records in a scrollable tree."""
        window = tk.Toplevel(self.root)
        window.title(title)
        window.geometry("1010x420")
        window.configure(bg="#eaf3fb")
        frame = ttk.Frame(window, padding=15)
        frame.pack(fill="both", expand=True)
        tree = ttk.Treeview(frame, columns=self.CSV_FIELDS, show="headings")
        for field in self.CSV_FIELDS:
            tree.heading(field, text=field)
            tree.column(field, width=130, anchor="center")
        tree.column("Employee Name", width=175, anchor="w")
        tree.column("Department", width=135, anchor="w")
        tree.column("Position", width=135, anchor="w")
        for record in records:
            tree.insert("", "end", values=[record.get(field, "") for field in self.CSV_FIELDS])
        scrollbar = ttk.Scrollbar(frame, orient="horizontal", command=tree.xview)
        tree.configure(xscrollcommand=scrollbar.set)
        tree.pack(fill="both", expand=True)
        scrollbar.pack(fill="x")

    # ------------------------------------------------------------------
    # Payslip, reset, and application controls
    # ------------------------------------------------------------------
    def generate_payslip(self):
        """Display the currently computed payroll as a read-only text payslip."""
        if self.current_payroll is None and not self.calculate_payroll(show_message=False):
            return
        payroll = self.current_payroll
        lines = [
            "=" * 62, "                 EMPLOYEE PAYSLIP", "=" * 62,
            f"Generated: {datetime.now().strftime('%B %d, %Y %I:%M %p')}", "",
            "EMPLOYEE INFORMATION", "-" * 62,
            f"Employee Name : {payroll['Employee Name']}", f"Employee ID   : {payroll['Employee ID']}",
            f"Department    : {payroll['Department']}", f"Position      : {payroll['Position']}", "",
            "PAYROLL DETAILS", "-" * 62,
            f"Salary Type   : {payroll['Salary Type']} ({payroll['Multiplier']:.3f}x)",
            f"Hourly Rate   : {self._money(payroll['Hourly Rate'])}", f"Regular Hours : {payroll['Regular Hours']:,.2f}",
            f"Overtime Hours: {payroll['Overtime Hours']:,.2f}", f"Regular Pay   : {self._money(payroll['Regular Pay'])}",
            f"Overtime Pay  : {self._money(payroll['Overtime Pay'])}", "",
            "SALARY AND DEDUCTIONS", "-" * 62,
            f"Gross Salary      : {self._money(payroll['Gross Salary'])}", f"Pag-IBIG          : {self._money(payroll['Pag-IBIG'])}",
            f"GSIS              : {self._money(payroll['GSIS'])}", f"PhilHealth        : {self._money(payroll['PhilHealth'])}",
            f"Income Tax        : {self._money(payroll['Income Tax'])}", f"Total Deduction   : {self._money(payroll['Total Deduction'])}",
            "=" * 62, f"NET SALARY        : {self._money(payroll['Net Salary'])}", "=" * 62,
        ]
        window = tk.Toplevel(self.root)
        window.title("Employee Payslip")
        window.geometry("610x630")
        window.configure(bg="#eaf3fb")
        text = tk.Text(window, font=("Consolas", 10), padx=20, pady=18, wrap="none", bg="white", fg="#17324d", relief="flat")
        text.pack(fill="both", expand=True, padx=16, pady=16)
        text.insert("1.0", "\n".join(lines))
        text.configure(state="disabled")
        self.status_var.set("Payslip generated.")

    def clear_fields(self):
        """Clear data-entry and calculation values after user confirmation."""
        if any(variable.get() for variable in (self.name_var, self.id_var, self.department_var, self.position_var, self.hourly_rate_var, self.regular_hours_var, self.overtime_hours_var)):
            if not messagebox.askyesno("Clear Fields", "Clear all employee and payroll fields?"):
                return
        for variable in (self.name_var, self.id_var, self.department_var, self.position_var, self.hourly_rate_var, self.regular_hours_var, self.overtime_hours_var):
            variable.set("")
        self.salary_type_var.set("Regular Day")
        self._update_multiplier_label()
        self.current_payroll = None
        for variable in self.result_vars.values():
            variable.set("₱0.00")
        self.status_var.set("Fields cleared. Ready for a new payroll entry.")

    def exit_application(self):
        """Close the application after a confirmation prompt."""
        if messagebox.askyesno("Exit", "Are you sure you want to exit the Payroll Management System?"):
            self.root.destroy()


def main():
    """Start the Payroll Management System."""
    root = tk.Tk()
    PayrollSystem(root)
    root.mainloop()


if __name__ == "__main__":
    main()
