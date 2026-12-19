"""
Name: Piyush Kumar Barnwal
Roll Number: RU-25-10966
Unit: Unit 3 - Object-Oriented Programming in Python
Question Number: 3.2 - University Employee & Payroll System
"""


class Employee:
    """Base class representing a university employee."""

    def __init__(self, emp_id: str, name: str, department: str, base_salary: float) -> None:
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self) -> float:
        """Return monthly salary."""
        return self.base_salary

    def get_role(self) -> str:
        return "Employee"

    def display_info(self) -> str:
        """Return formatted single-line summary of the employee."""
        return (
            f"{self.emp_id:<8} {self.name:<22} {self.department:<18} "
            f"{self.get_role():<12} Rs. {self.calculate_salary():>10,.2f}"
        )


class FullTimeEmployee(Employee):
    """Full-time faculty/staff receiving base salary + HRA + DA + bonus."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        base_salary: float,
        hra_pct: float = 0.20,
        da_pct: float = 0.15,
        bonus: float = 0.0,
    ) -> None:
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct = hra_pct
        self.da_pct = da_pct
        self.bonus = float(bonus)

    def calculate_salary(self) -> float:
        hra = self.base_salary * self.hra_pct
        da = self.base_salary * self.da_pct
        return round(self.base_salary + hra + da + self.bonus, 2)

    def get_role(self) -> str:
        return "Full-Time"

    def display_info(self) -> str:
        return (
            f"{super().display_info()}  "
            f"(Base: {self.base_salary:,.0f}, HRA: {int(self.hra_pct * 100)}%, "
            f"DA: {int(self.da_pct * 100)}%, Bonus: {self.bonus:,.0f})"
        )


class PartTimeEmployee(Employee):
    """Part-time lecturer/staff paid by hourly rate multiplied by hours worked."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        hourly_rate: float,
        hours_worked: float,
    ) -> None:
        super().__init__(emp_id, name, department, base_salary=0.0)
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = float(hours_worked)

    def calculate_salary(self) -> float:
        return round(self.hourly_rate * self.hours_worked, 2)

    def get_role(self) -> str:
        return "Part-Time"

    def display_info(self) -> str:
        return (
            f"{super().display_info()}  "
            f"(Rate: Rs. {self.hourly_rate:,.0f}/hr x {self.hours_worked:.1f} hrs)"
        )


class Intern(Employee):
    """Student intern receiving a fixed stipend scaled by an attendance factor."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        stipend: float,
        attendance_factor: float,
    ) -> None:
        if not 0.0 <= attendance_factor <= 1.0:
            raise ValueError("Attendance factor must be between 0.0 and 1.0.")
        super().__init__(emp_id, name, department, base_salary=stipend)
        self.attendance_factor = float(attendance_factor)

    def calculate_salary(self) -> float:
        return round(self.base_salary * self.attendance_factor, 2)

    def get_role(self) -> str:
        return "Intern"

    def display_info(self) -> str:
        return (
            f"{super().display_info()}  "
            f"(Stipend: {self.base_salary:,.0f}, Attendance: {self.attendance_factor * 100:.0f}%)"
        )


def generate_payroll_report(employees: list[Employee]) -> None:
    """Generate a polymorphic monthly payroll report across mixed employee types."""
    print("\n" + "=" * 118)
    print("                           UNIVERSITY MONTHLY PAYROLL REPORT")
    print("=" * 118)
    print(
        f"{'Emp ID':<8} {'Name':<22} {'Department':<18} "
        f"{'Type':<12} {'Net Salary':>14}  {'Compensation Breakdown'}"
    )
    print("-" * 118)

    total_expenditure = 0.0
    role_totals: dict[str, float] = {}

    for emp in employees:
        # Polymorphic dispatch on display_info() and calculate_salary()
        salary = emp.calculate_salary()
        total_expenditure += salary
        role = emp.get_role()
        role_totals[role] = role_totals.get(role, 0.0) + salary
        print(emp.display_info())

    print("-" * 118)
    print("Category-Wise Expenditure:")
    for role, subtotal in role_totals.items():
        print(f"  - {role:<12}: Rs. {subtotal:>12,.2f}")
    print("-" * 118)
    print(f"TOTAL EMPLOYEES           : {len(employees)}")
    print(f"TOTAL MONTHLY EXPENDITURE : Rs. {total_expenditure:,.2f}")
    print(f"AVERAGE PAYOUT            : Rs. {total_expenditure / len(employees):,.2f}")
    print("=" * 118)


def main() -> None:
    """Create mixed Employee subclasses and print the monthly payroll report."""
    staff: list[Employee] = [
        FullTimeEmployee("EMP101", "Dr. Ananya Sharma", "Computer Science", 85000, 0.25, 0.15, 10000),
        FullTimeEmployee("EMP102", "Prof. Rajesh Mehta", "Mathematics", 72000, 0.20, 0.15, 5000),
        FullTimeEmployee("EMP103", "Ms. Neha Kapoor", "Administration", 48000, 0.20, 0.12, 3000),
        PartTimeEmployee("EMP201", "Mr. Vikram Nair", "Physics", hourly_rate=950, hours_worked=36),
        PartTimeEmployee("EMP202", "Ms. Priya Joshi", "English", hourly_rate=800, hours_worked=28.5),
        Intern("EMP301", "Piyush Kumar Barnwal", "AI Research Lab", stipend=18000, attendance_factor=0.95),
        Intern("EMP302", "Rohan Gupta", "Web Systems", stipend=15000, attendance_factor=0.88),
    ]
    generate_payroll_report(staff)


if __name__ == "__main__":
    main()
