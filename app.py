"""
Zero of Functions (ZOF) Solver - Web GUI using Flask
"""

from flask import Flask, render_template, request, jsonify
import math
from typing import Callable, Tuple, Dict, List
import traceback

app = Flask(__name__)


class RootFindingMethod:
    """Abstract base class for root-finding methods"""
    
    def __init__(self, func: Callable, tolerance: float = 1e-6, max_iterations: int = 100):
        self.func = func
        self.tolerance = tolerance
        self.max_iterations = max_iterations
        self.iterations = []
        self.root = None
        self.error = None
        self.iteration_count = 0
    
    def record_iteration(self, iteration: int, root: float, func_val: float, error: float = None):
        """Record iteration details"""
        self.iterations.append({
            'iteration': iteration,
            'root': f"{root:.10e}",
            'f_x': f"{func_val:.10e}",
            'error': f"{error:.10e}" if error is not None else "N/A"
        })


class BisectionMethod(RootFindingMethod):
    """Bisection Method for finding roots"""
    
    def solve(self, a: float, b: float) -> Tuple[float, float, int, List[Dict]]:
        """Find root using bisection method"""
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
        """Find root using Regula Falsi method"""
        if self.func(a) * self.func(b) > 0:
            raise ValueError("f(a) and f(b) must have opposite signs")
        
        self.iterations = []
        iteration = 0
        previous_c = a
        
        while iteration < self.max_iterations:
            fa = self.func(a)
            fb = self.func(b)
            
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
        """Find root using Secant method"""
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
        """Find root using Newton-Raphson method"""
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
        super().__init__(func, tolerance, max_iterations)
        self.g_func = g_func
    
    def solve(self, x0: float) -> Tuple[float, float, int, List[Dict]]:
        """Find root using Fixed Point Iteration"""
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
        """Find root using Modified Secant method"""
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


def create_function(func_str: str) -> Callable:
    """Create a function from string"""
    def func(x):
        try:
            return eval(func_str, {"__builtins__": {}, "x": x, "math": math})
        except Exception as e:
            raise ValueError(f"Error evaluating function: {str(e)}")
    return func


def create_derivative(deriv_str: str) -> Callable:
    """Create a derivative function from string"""
    def deriv(x):
        try:
            return eval(deriv_str, {"__builtins__": {}, "x": x, "math": math})
        except Exception as e:
            raise ValueError(f"Error evaluating derivative: {str(e)}")
    return deriv


@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')


@app.route('/api/solve', methods=['POST'])
def solve():
    """API endpoint for solving"""
    try:
        data = request.json
        method = data.get('method')
        func_str = data.get('function')
        tolerance = float(data.get('tolerance', 1e-6))
        max_iterations = int(data.get('max_iterations', 100))
        
        func = create_function(func_str)
        
        result = {}
        
        if method == 'bisection':
            a = float(data.get('a'))
            b = float(data.get('b'))
            
            if a >= b:
                return jsonify({'error': 'a must be less than b'}), 400
            
            solver = BisectionMethod(func, tolerance, max_iterations)
            root, error, iterations, details = solver.solve(a, b)
        
        elif method == 'regula_falsi':
            a = float(data.get('a'))
            b = float(data.get('b'))
            
            if a >= b:
                return jsonify({'error': 'a must be less than b'}), 400
            
            solver = RegulaFalsiMethod(func, tolerance, max_iterations)
            root, error, iterations, details = solver.solve(a, b)
        
        elif method == 'secant':
            x0 = float(data.get('x0'))
            x1 = float(data.get('x1'))
            
            solver = SecantMethod(func, tolerance, max_iterations)
            root, error, iterations, details = solver.solve(x0, x1)
        
        elif method == 'newton_raphson':
            x0 = float(data.get('x0'))
            deriv_str = data.get('derivative')
            derivative = create_derivative(deriv_str)
            
            solver = NewtonRaphsonMethod(func, derivative, tolerance, max_iterations)
            root, error, iterations, details = solver.solve(x0)
        
        elif method == 'fixed_point':
            x0 = float(data.get('x0'))
            g_str = data.get('g_function')
            g_func = create_function(g_str)
            
            solver = FixedPointIterationMethod(func, g_func, tolerance, max_iterations)
            root, error, iterations, details = solver.solve(x0)
        
        elif method == 'modified_secant':
            x0 = float(data.get('x0'))
            delta = float(data.get('delta', 1e-6))
            
            solver = ModifiedSecantMethod(func, tolerance, max_iterations, delta)
            root, error, iterations, details = solver.solve(x0)
        
        else:
            return jsonify({'error': 'Invalid method'}), 400
        
        return jsonify({
            'root': f"{root:.10e}",
            'error': f"{error:.10e}",
            'iterations': iterations,
            'details': details,
            'success': True
        })
    
    except ValueError as e:
        return jsonify({'error': str(e), 'success': False}), 400
    except Exception as e:
        return jsonify({'error': f"An error occurred: {str(e)}", 'success': False, 'traceback': traceback.format_exc()}), 500


if __name__ == '__main__':
    app.run(debug=True)
