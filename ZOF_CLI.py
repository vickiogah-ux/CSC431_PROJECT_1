"""
Zero of Functions (ZOF) Solver - Command Line Interface
Implements 6 numerical methods for finding roots of nonlinear equations
Author: CSC 431 Project 1
"""

import math
from typing import Callable, Tuple, Dict, List
from abc import ABC, abstractmethod


class RootFindingMethod(ABC):
    """Abstract base class for root-finding methods"""
    
    def __init__(self, func: Callable, tolerance: float = 1e-6, max_iterations: int = 100):
        self.func = func
        self.tolerance = tolerance
        self.max_iterations = max_iterations
        self.iterations = []
        self.root = None
        self.error = None
        self.iteration_count = 0
    
    @abstractmethod
    def solve(self, *args, **kwargs) -> Tuple[float, float, int, List[Dict]]:
        """
        Solve for root and return (root, error, iterations, iteration_details)
        """
        pass
    
    def record_iteration(self, iteration: int, root: float, func_val: float, error: float = None):
        """Record iteration details"""
        self.iterations.append({
            'iteration': iteration,
            'root': root,
            'f(x)': func_val,
            'error': error
        })


class BisectionMethod(RootFindingMethod):
    """Bisection Method for finding roots"""
    
    def solve(self, a: float, b: float) -> Tuple[float, float, int, List[Dict]]:
        """
        Find root using bisection method
        Args:
            a: Left endpoint
            b: Right endpoint
        Returns:
            Tuple of (root, error, iterations, iteration_details)
        """
        if self.func(a) * self.func(b) > 0:
            raise ValueError("f(a) and f(b) must have opposite signs")
        
        self.iterations = []
        iteration = 0
        
        while iteration < self.max_iterations:
            c = (a + b) / 2
            fc = self.func(c)
            error = abs(b - a) / 2
            
            self.record_iteration(iteration + 1, c, fc, error)
            
            if error < self.tolerance or abs(fc) < self.tolerance:
                self.root = c
                self.error = error
                self.iteration_count = iteration + 1
                return c, error, iteration + 1, self.iterations
            
            if self.func(a) * fc < 0:
                b = c
            else:
                a = c
            
            iteration += 1
        
        self.root = (a + b) / 2
        self.error = abs(b - a) / 2
        self.iteration_count = iteration
        return self.root, self.error, iteration, self.iterations


class RegulaFalsiMethod(RootFindingMethod):
    """Regula Falsi (False Position) Method"""
    
    def solve(self, a: float, b: float) -> Tuple[float, float, int, List[Dict]]:
        """
        Find root using Regula Falsi method
        Args:
            a: Left endpoint
            b: Right endpoint
        Returns:
            Tuple of (root, error, iterations, iteration_details)
        """
        if self.func(a) * self.func(b) > 0:
            raise ValueError("f(a) and f(b) must have opposite signs")
        
        self.iterations = []
        iteration = 0
        previous_c = a
        
        while iteration < self.max_iterations:
            fa = self.func(a)
            fb = self.func(b)
            
            # Prevent division by zero
            if fa == fb:
                raise ValueError("Cannot divide by zero: f(a) = f(b)")
            
            c = a - (fa * (b - a)) / (fb - fa)
            fc = self.func(c)
            error = abs(c - previous_c)
            
            self.record_iteration(iteration + 1, c, fc, error)
            
            if error < self.tolerance or abs(fc) < self.tolerance:
                self.root = c
                self.error = error
                self.iteration_count = iteration + 1
                return c, error, iteration + 1, self.iterations
            
            if self.func(a) * fc < 0:
                b = c
            else:
                a = c
            
            previous_c = c
            iteration += 1
        
        self.root = c
        self.error = error
        self.iteration_count = iteration
        return c, error, iteration, self.iterations


class SecantMethod(RootFindingMethod):
    """Secant Method for finding roots"""
    
    def solve(self, x0: float, x1: float) -> Tuple[float, float, int, List[Dict]]:
        """
        Find root using Secant method
        Args:
            x0: First initial guess
            x1: Second initial guess
        Returns:
            Tuple of (root, error, iterations, iteration_details)
        """
        self.iterations = []
        iteration = 0
        
        while iteration < self.max_iterations:
            fx0 = self.func(x0)
            fx1 = self.func(x1)
            
            if fx1 == fx0:
                raise ValueError("Cannot divide by zero: f(x1) = f(x0)")
            
            x2 = x1 - (fx1 * (x1 - x0)) / (fx1 - fx0)
            fx2 = self.func(x2)
            error = abs(x2 - x1)
            
            self.record_iteration(iteration + 1, x2, fx2, error)
            
            if error < self.tolerance or abs(fx2) < self.tolerance:
                self.root = x2
                self.error = error
                self.iteration_count = iteration + 1
                return x2, error, iteration + 1, self.iterations
            
            x0, x1 = x1, x2
            iteration += 1
        
        self.root = x1
        self.error = error
        self.iteration_count = iteration
        return x1, error, iteration, self.iterations


class NewtonRaphsonMethod(RootFindingMethod):
    """Newton-Raphson Method for finding roots"""
    
    def __init__(self, func: Callable, derivative: Callable, tolerance: float = 1e-6, max_iterations: int = 100):
        super().__init__(func, tolerance, max_iterations)
        self.derivative = derivative
    
    def solve(self, x0: float) -> Tuple[float, float, int, List[Dict]]:
        """
        Find root using Newton-Raphson method
        Args:
            x0: Initial guess
        Returns:
            Tuple of (root, error, iterations, iteration_details)
        """
        self.iterations = []
        iteration = 0
        x = x0
        
        while iteration < self.max_iterations:
            fx = self.func(x)
            fpx = self.derivative(x)
            
            if fpx == 0:
                raise ValueError("Derivative is zero - method cannot continue")
            
            x_new = x - fx / fpx
            error = abs(x_new - x)
            
            self.record_iteration(iteration + 1, x_new, self.func(x_new), error)
            
            if error < self.tolerance or abs(self.func(x_new)) < self.tolerance:
                self.root = x_new
                self.error = error
                self.iteration_count = iteration + 1
                return x_new, error, iteration + 1, self.iterations
            
            x = x_new
            iteration += 1
        
        self.root = x
        self.error = error
        self.iteration_count = iteration
        return x, error, iteration, self.iterations


class FixedPointIterationMethod(RootFindingMethod):
    """Fixed Point Iteration Method"""
    
    def __init__(self, func: Callable, g_func: Callable, tolerance: float = 1e-6, max_iterations: int = 100):
        """
        Args:
            func: Original function f(x)
            g_func: Iteration function g(x) where x = g(x)
            tolerance: Convergence tolerance
            max_iterations: Maximum iterations
        """
        super().__init__(func, tolerance, max_iterations)
        self.g_func = g_func
    
    def solve(self, x0: float) -> Tuple[float, float, int, List[Dict]]:
        """
        Find root using Fixed Point Iteration
        Args:
            x0: Initial guess
        Returns:
            Tuple of (root, error, iterations, iteration_details)
        """
        self.iterations = []
        iteration = 0
        x = x0
        
        while iteration < self.max_iterations:
            x_new = self.g_func(x)
            error = abs(x_new - x)
            
            self.record_iteration(iteration + 1, x_new, self.func(x_new), error)
            
            if error < self.tolerance or abs(self.func(x_new)) < self.tolerance:
                self.root = x_new
                self.error = error
                self.iteration_count = iteration + 1
                return x_new, error, iteration + 1, self.iterations
            
            x = x_new
            iteration += 1
        
        self.root = x
        self.error = error
        self.iteration_count = iteration
        return x, error, iteration, self.iterations


class ModifiedSecantMethod(RootFindingMethod):
    """Modified Secant Method using perturbation"""
    
    def __init__(self, func: Callable, tolerance: float = 1e-6, max_iterations: int = 100, delta: float = 1e-6):
        super().__init__(func, tolerance, max_iterations)
        self.delta = delta
    
    def solve(self, x0: float) -> Tuple[float, float, int, List[Dict]]:
        """
        Find root using Modified Secant method
        Args:
            x0: Initial guess
        Returns:
            Tuple of (root, error, iterations, iteration_details)
        """
        self.iterations = []
        iteration = 0
        x = x0
        
        while iteration < self.max_iterations:
            fx = self.func(x)
            fx_perturbed = self.func(x + self.delta * x)
            
            denominator = (fx_perturbed - fx) / (self.delta * x) if x != 0 else (fx_perturbed - fx) / self.delta
            
            if denominator == 0:
                raise ValueError("Cannot compute: denominator is zero")
            
            x_new = x - fx / denominator
            error = abs(x_new - x)
            
            self.record_iteration(iteration + 1, x_new, self.func(x_new), error)
            
            if error < self.tolerance or abs(self.func(x_new)) < self.tolerance:
                self.root = x_new
                self.error = error
                self.iteration_count = iteration + 1
                return x_new, error, iteration + 1, self.iterations
            
            x = x_new
            iteration += 1
        
        self.root = x
        self.error = error
        self.iteration_count = iteration
        return x, error, iteration, self.iterations


class ZOFSolver:
    """Main CLI interface for Zero of Functions Solver"""
    
    def __init__(self):
        self.methods = {
            '1': 'Bisection Method',
            '2': 'Regula Falsi (False Position) Method',
            '3': 'Secant Method',
            '4': 'Newton-Raphson Method',
            '5': 'Fixed Point Iteration Method',
            '6': 'Modified Secant Method'
        }
    
    def display_menu(self):
        """Display main menu"""
        print("\n" + "="*60)
        print("ZERO OF FUNCTIONS (ZOF) SOLVER - CLI")
        print("="*60)
        print("\nSelect a root-finding method:")
        for key, value in self.methods.items():
            print(f"  {key}. {value}")
        print("  0. Exit")
        print("="*60)
    
    def get_function_input(self) -> Callable:
        """Get function from user input"""
        print("\nEnter the function f(x):")
        print("Examples: x**3 - 2*x - 5, x**2 - 4, math.sin(x) - x/2")
        func_str = input("f(x) = ").strip()
        
        def func(x):
            try:
                return eval(func_str, {"__builtins__": {}, "x": x, "math": math})
            except Exception as e:
                raise ValueError(f"Error evaluating function: {e}")
        
        return func
    
    def get_tolerance_and_iterations(self) -> Tuple[float, int]:
        """Get tolerance and max iterations"""
        while True:
            try:
                tol = float(input("\nEnter tolerance (default 1e-6): ") or "1e-6")
                if tol <= 0:
                    print("Tolerance must be positive")
                    continue
                break
            except ValueError:
                print("Invalid input. Please enter a number.")
        
        while True:
            try:
                max_iter = int(input("Enter maximum iterations (default 100): ") or "100")
                if max_iter <= 0:
                    print("Maximum iterations must be positive")
                    continue
                break
            except ValueError:
                print("Invalid input. Please enter an integer.")
        
        return tol, max_iter
    
    def run_bisection(self):
        """Run Bisection method"""
        func = self.get_function_input()
        
        while True:
            try:
                a = float(input("\nEnter left endpoint (a): "))
                b = float(input("Enter right endpoint (b): "))
                if a >= b:
                    print("a must be less than b")
                    continue
                break
            except ValueError:
                print("Invalid input. Please enter numbers.")
        
        tol, max_iter = self.get_tolerance_and_iterations()
        
        try:
            method = BisectionMethod(func, tol, max_iter)
            root, error, iterations, details = method.solve(a, b)
            self.display_results("Bisection Method", root, error, iterations, details)
        except Exception as e:
            print(f"Error: {e}")
    
    def run_regula_falsi(self):
        """Run Regula Falsi method"""
        func = self.get_function_input()
        
        while True:
            try:
                a = float(input("\nEnter left endpoint (a): "))
                b = float(input("Enter right endpoint (b): "))
                if a >= b:
                    print("a must be less than b")
                    continue
                break
            except ValueError:
                print("Invalid input. Please enter numbers.")
        
        tol, max_iter = self.get_tolerance_and_iterations()
        
        try:
            method = RegulaFalsiMethod(func, tol, max_iter)
            root, error, iterations, details = method.solve(a, b)
            self.display_results("Regula Falsi Method", root, error, iterations, details)
        except Exception as e:
            print(f"Error: {e}")
    
    def run_secant(self):
        """Run Secant method"""
        func = self.get_function_input()
        
        while True:
            try:
                x0 = float(input("\nEnter first initial guess (x0): "))
                x1 = float(input("Enter second initial guess (x1): "))
                break
            except ValueError:
                print("Invalid input. Please enter numbers.")
        
        tol, max_iter = self.get_tolerance_and_iterations()
        
        try:
            method = SecantMethod(func, tol, max_iter)
            root, error, iterations, details = method.solve(x0, x1)
            self.display_results("Secant Method", root, error, iterations, details)
        except Exception as e:
            print(f"Error: {e}")
    
    def run_newton_raphson(self):
        """Run Newton-Raphson method"""
        func = self.get_function_input()
        
        print("\nEnter the derivative f'(x):")
        print("Examples: 3*x**2 - 2, 2*x, math.cos(x) - 1/2")
        deriv_str = input("f'(x) = ").strip()
        
        def derivative(x):
            try:
                return eval(deriv_str, {"__builtins__": {}, "x": x, "math": math})
            except Exception as e:
                raise ValueError(f"Error evaluating derivative: {e}")
        
        while True:
            try:
                x0 = float(input("\nEnter initial guess (x0): "))
                break
            except ValueError:
                print("Invalid input. Please enter a number.")
        
        tol, max_iter = self.get_tolerance_and_iterations()
        
        try:
            method = NewtonRaphsonMethod(func, derivative, tol, max_iter)
            root, error, iterations, details = method.solve(x0)
            self.display_results("Newton-Raphson Method", root, error, iterations, details)
        except Exception as e:
            print(f"Error: {e}")
    
    def run_fixed_point(self):
        """Run Fixed Point Iteration method"""
        func = self.get_function_input()
        
        print("\nEnter the iteration function g(x):")
        print("Examples: (x**3 - 5) / 2, x - (x**2 - 4) / (2*x)")
        g_str = input("g(x) = ").strip()
        
        def g_func(x):
            try:
                return eval(g_str, {"__builtins__": {}, "x": x, "math": math})
            except Exception as e:
                raise ValueError(f"Error evaluating g(x): {e}")
        
        while True:
            try:
                x0 = float(input("\nEnter initial guess (x0): "))
                break
            except ValueError:
                print("Invalid input. Please enter a number.")
        
        tol, max_iter = self.get_tolerance_and_iterations()
        
        try:
            method = FixedPointIterationMethod(func, g_func, tol, max_iter)
            root, error, iterations, details = method.solve(x0)
            self.display_results("Fixed Point Iteration Method", root, error, iterations, details)
        except Exception as e:
            print(f"Error: {e}")
    
    def run_modified_secant(self):
        """Run Modified Secant method"""
        func = self.get_function_input()
        
        while True:
            try:
                x0 = float(input("\nEnter initial guess (x0): "))
                break
            except ValueError:
                print("Invalid input. Please enter a number.")
        
        tol, max_iter = self.get_tolerance_and_iterations()
        
        delta = 1e-6
        try:
            delta_input = input("Enter perturbation factor delta (default 1e-6): ").strip()
            if delta_input:
                delta = float(delta_input)
        except ValueError:
            print(f"Invalid input. Using default delta = {delta}")
        
        try:
            method = ModifiedSecantMethod(func, tol, max_iter, delta)
            root, error, iterations, details = method.solve(x0)
            self.display_results("Modified Secant Method", root, error, iterations, details)
        except Exception as e:
            print(f"Error: {e}")
    
    def display_results(self, method_name: str, root: float, error: float, iterations: int, details: List[Dict]):
        """Display results in formatted manner"""
        print("\n" + "="*80)
        print(f"RESULTS - {method_name}")
        print("="*80)
        
        print("\nITERATION DETAILS:")
        print("-" * 80)
        print(f"{'Iter':>5} {'Root/X Value':>20} {'F(x) Value':>20} {'Error':>20}")
        print("-" * 80)
        
        for detail in details:
            print(f"{detail['iteration']:>5} {detail['root']:>20.10e} {detail['f(x)']:>20.10e} {detail.get('error', 0):>20.10e}")
        
        print("-" * 80)
        print(f"\nFINAL RESULTS:")
        print(f"  Estimated Root: {root:.10e}")
        print(f"  Final Error: {error:.10e}")
        print(f"  Iterations Executed: {iterations}")
        print("="*80)
    
    def run(self):
        """Main CLI loop"""
        while True:
            self.display_menu()
            choice = input("Enter your choice: ").strip()
            
            if choice == '0':
                print("\nThank you for using ZOF Solver. Goodbye!")
                break
            elif choice == '1':
                self.run_bisection()
            elif choice == '2':
                self.run_regula_falsi()
            elif choice == '3':
                self.run_secant()
            elif choice == '4':
                self.run_newton_raphson()
            elif choice == '5':
                self.run_fixed_point()
            elif choice == '6':
                self.run_modified_secant()
            else:
                print("Invalid choice. Please try again.")
            
            input("\nPress Enter to continue...")


def main():
    """Entry point"""
    solver = ZOFSolver()
    solver.run()


if __name__ == "__main__":
    main()
