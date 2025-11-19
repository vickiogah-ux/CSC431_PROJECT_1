// Zero of Functions (ZOF) Solver - Frontend JavaScript

function updateInputFields() {
    const method = document.getElementById('method').value;
    
    // Hide all method-specific inputs
    document.getElementById('bisection-inputs').style.display = 'none';
    document.getElementById('regula-inputs').style.display = 'none';
    document.getElementById('secant-inputs').style.display = 'none';
    document.getElementById('newton-inputs').style.display = 'none';
    document.getElementById('fixed-inputs').style.display = 'none';
    document.getElementById('modified-inputs').style.display = 'none';
    
    // Show relevant inputs based on selected method
    if (method === 'bisection') {
        document.getElementById('bisection-inputs').style.display = 'block';
    } else if (method === 'regula_falsi') {
        document.getElementById('regula-inputs').style.display = 'block';
    } else if (method === 'secant') {
        document.getElementById('secant-inputs').style.display = 'block';
    } else if (method === 'newton_raphson') {
        document.getElementById('newton-inputs').style.display = 'block';
    } else if (method === 'fixed_point') {
        document.getElementById('fixed-inputs').style.display = 'block';
    } else if (method === 'modified_secant') {
        document.getElementById('modified-inputs').style.display = 'block';
    }
}

function formatScientific(value) {
    return parseFloat(value).toExponential(10);
}

function displayResults(data) {
    const container = document.getElementById('results-container');
    
    if (!data.success) {
        container.innerHTML = `
            <div class="error-message show">
                <strong>Error:</strong> ${data.error}
            </div>
        `;
        return;
    }
    
    let html = `
        <div class="success-message show">
            <strong>Success!</strong> Root found successfully.
        </div>
        
        <div class="results-summary">
            <h3>Solution Summary</h3>
            <div class="result-item">
                <span class="result-label">Estimated Root (x):</span>
                <span class="result-value">${data.root}</span>
            </div>
            <div class="result-item">
                <span class="result-label">Final Error (ε):</span>
                <span class="result-value">${data.error}</span>
            </div>
            <div class="result-item">
                <span class="result-label">Iterations Executed:</span>
                <span class="result-value">${data.iterations}</span>
            </div>
        </div>
        
        <h3>Iteration Details</h3>
        <table class="iterations-table">
            <thead>
                <tr>
                    <th>Iteration</th>
                    <th>Root/X Value</th>
                    <th>F(x) Value</th>
                    <th>Error (ε)</th>
                </tr>
            </thead>
            <tbody>
    `;
    
    data.details.forEach(detail => {
        html += `
            <tr>
                <td>${detail.iteration}</td>
                <td>${detail.root}</td>
                <td>${detail.f_x}</td>
                <td>${detail.error}</td>
            </tr>
        `;
    });
    
    html += `
            </tbody>
        </table>
    `;
    
    container.innerHTML = html;
}

document.getElementById('solverForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const method = document.getElementById('method').value;
    const func = document.getElementById('function').value;
    const tolerance = document.getElementById('tolerance').value;
    const maxIterations = document.getElementById('max_iterations').value;
    
    if (!method || !func) {
        alert('Please select a method and enter a function');
        return;
    }
    
    // Prepare request data based on selected method
    const requestData = {
        method: method,
        function: func,
        tolerance: tolerance,
        max_iterations: maxIterations
    };
    
    // Add method-specific parameters
    if (method === 'bisection') {
        const a = document.getElementById('a').value;
        const b = document.getElementById('b').value;
        if (!a || !b) {
            alert('Please enter both endpoints');
            return;
        }
        requestData.a = a;
        requestData.b = b;
    } 
    else if (method === 'regula_falsi') {
        const a = document.getElementById('a_rf').value;
        const b = document.getElementById('b_rf').value;
        if (!a || !b) {
            alert('Please enter both endpoints');
            return;
        }
        requestData.a = a;
        requestData.b = b;
    }
    else if (method === 'secant') {
        const x0 = document.getElementById('x0_sec').value;
        const x1 = document.getElementById('x1_sec').value;
        if (!x0 || !x1) {
            alert('Please enter both initial guesses');
            return;
        }
        requestData.x0 = x0;
        requestData.x1 = x1;
    }
    else if (method === 'newton_raphson') {
        const deriv = document.getElementById('derivative').value;
        const x0 = document.getElementById('x0_nr').value;
        if (!deriv || !x0) {
            alert('Please enter the derivative and initial guess');
            return;
        }
        requestData.derivative = deriv;
        requestData.x0 = x0;
    }
    else if (method === 'fixed_point') {
        const g = document.getElementById('g_function').value;
        const x0 = document.getElementById('x0_fp').value;
        if (!g || !x0) {
            alert('Please enter the iteration function g(x) and initial guess');
            return;
        }
        requestData.g_function = g;
        requestData.x0 = x0;
    }
    else if (method === 'modified_secant') {
        const x0 = document.getElementById('x0_ms').value;
        const delta = document.getElementById('delta').value;
        if (!x0) {
            alert('Please enter initial guess');
            return;
        }
        requestData.x0 = x0;
        requestData.delta = delta || '1e-6';
    }
    
    // Show loading state
    const resultsContainer = document.getElementById('results-container');
    resultsContainer.innerHTML = `
        <div class="loading show">
            <div class="spinner"></div>
            <p>Solving... Please wait.</p>
        </div>
    `;
    
    try {
        const response = await fetch('/api/solve', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(requestData)
        });
        
        const data = await response.json();
        
        if (response.ok) {
            displayResults(data);
        } else {
            resultsContainer.innerHTML = `
                <div class="error-message show">
                    <strong>Error:</strong> ${data.error}
                </div>
            `;
        }
    } catch (error) {
        resultsContainer.innerHTML = `
            <div class="error-message show">
                <strong>Error:</strong> ${error.message}
            </div>
        `;
    }
});

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    console.log('ZOF Solver loaded successfully');
});
