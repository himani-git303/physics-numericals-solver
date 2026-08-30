#!/usr/bin/env python3
"""
Physics Numericals Solver
A comprehensive tool to solve physics problems based on selected formulas and user-provided data
"""

import math
from typing import Dict, List, Tuple, Callable, Any

class PhysicsSolver:
    """Main class to handle physics numericals solving"""
    
    def __init__(self):
        self.formulas = self._initialize_formulas()
        self.categories = self._organize_by_category()
    
    def _initialize_formulas(self) -> Dict[str, Dict[str, Any]]:
        """Initialize all available physics formulas"""
        return {
            # Kinematics
            "v = u + at": {
                "category": "Kinematics",
                "description": "Final velocity",
                "variables": {"v": "Final Velocity (m/s)", "u": "Initial Velocity (m/s)", 
                            "a": "Acceleration (m/s²)", "t": "Time (s)"},
                "formula": lambda u, a, t: u + a * t
            },
            "s = ut + 0.5*at²": {
                "category": "Kinematics",
                "description": "Displacement",
                "variables": {"s": "Displacement (m)", "u": "Initial Velocity (m/s)", 
                            "a": "Acceleration (m/s²)", "t": "Time (s)"},
                "formula": lambda u, a, t: u * t + 0.5 * a * t**2
            },
            "v² = u² + 2as": {
                "category": "Kinematics",
                "description": "Velocity using displacement",
                "variables": {"v": "Final Velocity (m/s)", "u": "Initial Velocity (m/s)", 
                            "a": "Acceleration (m/s²)", "s": "Displacement (m)"},
                "formula": lambda u, a, s: math.sqrt(u**2 + 2 * a * s)
            },
            
            # Dynamics
            "F = ma": {
                "category": "Dynamics",
                "description": "Newton's Second Law",
                "variables": {"F": "Force (N)", "m": "Mass (kg)", "a": "Acceleration (m/s²)"},
                "formula": lambda m, a: m * a
            },
            "F_friction = μ * N": {
                "category": "Dynamics",
                "description": "Friction Force",
                "variables": {"F": "Friction Force (N)", "μ": "Coefficient of Friction", 
                            "N": "Normal Force (N)"},
                "formula": lambda mu, N: mu * N
            },
            
            # Energy
            "KE = 0.5*mv²": {
                "category": "Energy",
                "description": "Kinetic Energy",
                "variables": {"KE": "Kinetic Energy (J)", "m": "Mass (kg)", "v": "Velocity (m/s)"},
                "formula": lambda m, v: 0.5 * m * v**2
            },
            "PE = mgh": {
                "category": "Energy",
                "description": "Potential Energy",
                "variables": {"PE": "Potential Energy (J)", "m": "Mass (kg)", 
                            "g": "Gravity (m/s²)", "h": "Height (m)"},
                "formula": lambda m, g, h: m * g * h
            },
            "W = F*s*cos(θ)": {
                "category": "Energy",
                "description": "Work Done",
                "variables": {"W": "Work (J)", "F": "Force (N)", "s": "Displacement (m)", 
                            "θ": "Angle (degrees)"},
                "formula": lambda F, s, theta_deg: F * s * math.cos(math.radians(theta_deg))
            },
            
            # Circular Motion
            "ω = v/r": {
                "category": "Circular Motion",
                "description": "Angular Velocity",
                "variables": {"ω": "Angular Velocity (rad/s)", "v": "Linear Velocity (m/s)", 
                            "r": "Radius (m)"},
                "formula": lambda v, r: v / r
            },
            "a_c = v²/r": {
                "category": "Circular Motion",
                "description": "Centripetal Acceleration",
                "variables": {"a": "Centripetal Acceleration (m/s²)", "v": "Velocity (m/s)", 
                            "r": "Radius (m)"},
                "formula": lambda v, r: v**2 / r
            },
            
            # Gravitation
            "F = G*m1*m2/r²": {
                "category": "Gravitation",
                "description": "Gravitational Force",
                "variables": {"F": "Force (N)", "G": "Gravitational Constant (6.67e-11)", 
                            "m1": "Mass 1 (kg)", "m2": "Mass 2 (kg)", "r": "Distance (m)"},
                "formula": lambda m1, m2, r: (6.67e-11) * m1 * m2 / (r**2)
            },
            
            # Waves & Sound
            "v = f*λ": {
                "category": "Waves & Sound",
                "description": "Wave Velocity",
                "variables": {"v": "Velocity (m/s)", "f": "Frequency (Hz)", "λ": "Wavelength (m)"},
                "formula": lambda f, wavelength: f * wavelength
            },
            
            # Electricity
            "V = I*R": {
                "category": "Electricity",
                "description": "Ohm's Law",
                "variables": {"V": "Voltage (V)", "I": "Current (A)", "R": "Resistance (Ω)"},
                "formula": lambda I, R: I * R
            },
            "P = I²*R": {
                "category": "Electricity",
                "description": "Power Dissipation",
                "variables": {"P": "Power (W)", "I": "Current (A)", "R": "Resistance (Ω)"},
                "formula": lambda I, R: I**2 * R
            },
            "Q = I*t": {
                "category": "Electricity",
                "description": "Electric Charge",
                "variables": {"Q": "Charge (C)", "I": "Current (A)", "t": "Time (s)"},
                "formula": lambda I, t: I * t
            },
            
            # Heat & Thermodynamics
            "Q = m*c*ΔT": {
                "category": "Heat & Thermodynamics",
                "description": "Heat Energy",
                "variables": {"Q": "Heat (J)", "m": "Mass (kg)", "c": "Specific Heat (J/kg°C)", 
                            "ΔT": "Temperature Change (°C)"},
                "formula": lambda m, c, delta_t: m * c * delta_t
            },
        }
    
    def _organize_by_category(self) -> Dict[str, List[str]]:
        """Organize formulas by category"""
        categories = {}
        for formula_name, details in self.formulas.items():
            category = details["category"]
            if category not in categories:
                categories[category] = []
            categories[category].append(formula_name)
        return categories
    
    def display_categories(self) -> None:
        """Display all available categories"""
        print("\n" + "="*60)
        print("PHYSICS NUMERICALS SOLVER - FORMULA CATEGORIES")
        print("="*60)
        for idx, category in enumerate(sorted(self.categories.keys()), 1):
            print(f"{idx}. {category}")
        print("="*60 + "\n")
    
    def display_formulas_by_category(self, category: str) -> None:
        """Display formulas in a specific category"""
        if category not in self.categories:
            print(f"Category '{category}' not found!")
            return
        
        print(f"\n{'='*60}")
        print(f"FORMULAS IN {category.upper()}")
        print('='*60)
        for idx, formula in enumerate(self.categories[category], 1):
            details = self.formulas[formula]
            print(f"{idx}. {formula}")
            print(f"   Description: {details['description']}")
            print()
    
    def solve_formula(self, formula_name: str, values: Dict[str, float]) -> Tuple[bool, Any, str]:
        """
        Solve a formula with given values
        Returns: (success, result, message)
        """
        if formula_name not in self.formulas:
            return False, None, f"Formula '{formula_name}' not found!"
        
        formula_data = self.formulas[formula_name]
        
        # Get the formula function
        formula_func = formula_data["formula"]
        
        # Extract required variables (exclude the result variable)
        required_vars = list(formula_data["variables"].keys())[1:]  # Skip first which is result
        
        # Check if all required values are provided
        missing_vars = [var for var in required_vars if var not in values]
        if missing_vars:
            return False, None, f"Missing variables: {', '.join(missing_vars)}"
        
        try:
            # Call formula with provided values
            result = formula_func(**{var: values[var] for var in required_vars})
            return True, result, "Calculation successful!"
        except Exception as e:
            return False, None, f"Error during calculation: {str(e)}"
    
    def get_formula_info(self, formula_name: str) -> Dict[str, Any]:
        """Get detailed information about a formula"""
        return self.formulas.get(formula_name, {})


class PhysicsSolverUI:
    """User Interface for Physics Solver"""
    
    def __init__(self):
        self.solver = PhysicsSolver()
    
    def run(self) -> None:
        """Main application loop"""
        print("\n" + "="*60)
        print("WELCOME TO PHYSICS NUMERICALS SOLVER")
        print("="*60)
        
        while True:
            self.display_main_menu()
            choice = input("\nEnter your choice: ").strip()
            
            if choice == "1":
                self.browse_formulas()
            elif choice == "2":
                self.solve_problem()
            elif choice == "3":
                self.search_formula()
            elif choice == "4":
                print("\nThank you for using Physics Numericals Solver!")
                break
            else:
                print("Invalid choice! Please try again.")
    
    def display_main_menu(self) -> None:
        """Display main menu"""
        print("\n" + "-"*60)
        print("MAIN MENU")
        print("-"*60)
        print("1. Browse Formulas by Category")
        print("2. Solve a Problem")
        print("3. Search for a Formula")
        print("4. Exit")
        print("-"*60)
    
    def browse_formulas(self) -> None:
        """Browse formulas by category"""
        self.solver.display_categories()
        
        categories = sorted(self.solver.categories.keys())
        try:
            choice = int(input("Select a category (enter number): "))
            if 1 <= choice <= len(categories):
                category = categories[choice - 1]
                self.solver.display_formulas_by_category(category)
                
                # Show formula details
                formula_list = self.solver.categories[category]
                try:
                    formula_choice = int(input("Select a formula (enter number): "))
                    if 1 <= formula_choice <= len(formula_list):
                        formula = formula_list[formula_choice - 1]
                        self.display_formula_details(formula)
                except ValueError:
                    print("Invalid input!")
            else:
                print("Invalid category choice!")
        except ValueError:
            print("Invalid input!")
    
    def display_formula_details(self, formula_name: str) -> None:
        """Display detailed information about a formula"""
        info = self.solver.get_formula_info(formula_name)
        
        print(f"\n{'='*60}")
        print(f"FORMULA: {formula_name}")
        print('='*60)
        print(f"Description: {info['description']}")
        print(f"Category: {info['category']}")
        print(f"\nVariables:")
        for var, description in info['variables'].items():
            print(f"  {var}: {description}")
        print('='*60)
    
    def solve_problem(self) -> None:
        """Interactive problem solver"""
        print("\n" + "="*60)
        print("SOLVE A PROBLEM")
        print("="*60)
        
        # List all formulas
        all_formulas = sorted(self.solver.formulas.keys())
        print("\nAvailable formulas:")
        for idx, formula in enumerate(all_formulas, 1):
            details = self.solver.formulas[formula]
            print(f"{idx}. {formula} - {details['description']}")
        
        try:
            choice = int(input("\nSelect a formula (enter number): "))
            if 1 <= choice <= len(all_formulas):
                formula_name = all_formulas[choice - 1]
                self.solve_with_formula(formula_name)
            else:
                print("Invalid choice!")
        except ValueError:
            print("Invalid input!")
    
    def solve_with_formula(self, formula_name: str) -> None:
        """Get user input and solve with selected formula"""
        info = self.solver.get_formula_info(formula_name)
        
        print(f"\n{'='*60}")
        print(f"SOLVING: {formula_name}")
        print(f"Description: {info['description']}")
        print('='*60)
        print("\nEnter the values for the following variables:")
        print("-"*60)
        
        values = {}
        required_vars = list(info['variables'].keys())[1:]  # Skip result variable
        
        for var in required_vars:
            description = info['variables'][var]
            while True:
                try:
                    value = float(input(f"{var} ({description}): "))
                    values[var] = value
                    break
                except ValueError:
                    print("Please enter a valid number!")
        
        # Solve the problem
        success, result, message = self.solver.solve_formula(formula_name, values)
        
        print("\n" + "="*60)
        print("SOLUTION")
        print("="*60)
        
        if success:
            result_var = list(info['variables'].keys())[0]
            print(f"\n✓ {message}")
            print(f"\n{result_var} = {result:.4f}")
            print(f"\nUnits: {info['variables'][result_var]}")
        else:
            print(f"\n✗ {message}")
        
        print("="*60)
    
    def search_formula(self) -> None:
        """Search for a formula by keyword"""
        keyword = input("\nEnter formula name or keyword to search: ").strip().lower()
        
        matching_formulas = []
        for formula_name, details in self.solver.formulas.items():
            if (keyword in formula_name.lower() or 
                keyword in details['description'].lower() or 
                keyword in details['category'].lower()):
                matching_formulas.append(formula_name)
        
        if matching_formulas:
            print(f"\n{'='*60}")
            print(f"SEARCH RESULTS: Found {len(matching_formulas)} formula(s)")
            print('='*60)
            for idx, formula in enumerate(matching_formulas, 1):
                details = self.solver.formulas[formula]
                print(f"\n{idx}. {formula}")
                print(f"   Category: {details['category']}")
                print(f"   Description: {details['description']}")
            
            try:
                choice = int(input(f"\nSelect a formula to view details (1-{len(matching_formulas)}): "))
                if 1 <= choice <= len(matching_formulas):
                    self.display_formula_details(matching_formulas[choice - 1])
            except ValueError:
                print("Invalid input!")
        else:
            print(f"\nNo formulas found matching '{keyword}'")


def main():
    """Entry point of the application"""
    app = PhysicsSolverUI()
    app.run()


if __name__ == "__main__":
    main()
