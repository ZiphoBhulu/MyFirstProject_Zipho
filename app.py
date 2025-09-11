"""
Financial Data Visualization App
--------------------------------
A simple Flask web application that allows users to:
- Upload an Excel file containing 12 months of financial data.
- Automatically generate a graph of Income vs Expense.
- Calculate summary statistics (highest/lowest months, averages).
- View details for a selected month.
Dependencies:
    Flask       → for the web framework
    Pandas      → for data handling
    Matplotlib  → for generating plots
    openpyxl    → for reading Excel files
Folder Structure:
    app.py          → main application file
    uploads/        → stores uploaded Excel files
    templates/      → HTML templates for rendering pages
    static/plot.png → generated graph (auto-overwritten)
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename
# -----------------------------
# Flask Application Setup
# -----------------------------
app = Flask(__name__)
# Folder where uploaded files are stored
app.config['UPLOAD_FOLDER'] = 'uploads'
# Allowed file types (Excel only in this case)
ALLOWED_EXTENSIONS = {'xlsx'}
# -----------------------------
# Helper Functions
# -----------------------------
def allowed_file(filename):
    """
    Check if the uploaded file has a valid extension (.xlsx).
    Returns True if valid, False otherwise.
    """
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS
# -----------------------------
# Routes
# -----------------------------
@app.route('/')
def index():
    """
    Home page:
    - Displays a file upload form.
    """
    return render_template('index.html')
@app.route('/upload', methods=['POST'])
def upload_file():
    """
    Handles file upload:
    1. Validates the uploaded file.
    2. Saves it in the uploads/ folder.
    3. Processes Excel data with Pandas.
    4. Generates a plot (Income vs Expense).
    5. Computes summary statistics.
    6. Renders results on results.html.
    """
    if 'file' not in request.files:
        return redirect(request.url)  # No file provided
    file = request.files['file']
    # Check if file is selected and allowed
    if file.filename == '' or not allowed_file(file.filename):
        return redirect(request.url)
    # Save the uploaded file safely
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)
    # Load Excel file into a Pandas DataFrame
    df = pd.read_excel(filepath)
    # Validate required columns
    if not {'Month', 'Income', 'Expense'}.issubset(df.columns):
        return "Excel file must contain 'Month', 'Income', and 'Expense' columns."
    # -----------------------------
    # Generate Plot (based on selected graph type)
    # -----------------------------
    graph_type = request.form.get('graph_type', 'line')
    plt.figure(figsize=(10, 5))
    if graph_type == 'line':
        plt.plot(df['Month'], df['Income'], label='Income', marker='o')
        plt.plot(df['Month'], df['Expense'], label='Expense', marker='o')
        plt.xlabel('Month')
        plt.ylabel('Amount')
        plt.title('Income vs Expense (Line Graph)')
        plt.legend()
        plt.grid(True)
        plt.xticks(rotation=45)
        plt.tight_layout()
    elif graph_type == 'bar':
        x = range(len(df['Month']))
        plt.bar(x, df['Income'], width=0.4, label='Income', align='center')
        plt.bar(x, df['Expense'], width=0.4, label='Expense', align='edge')
        plt.xlabel('Month')
        plt.ylabel('Amount')
        plt.title('Income vs Expense (Bar Graph)')
        plt.xticks(x, df['Month'], rotation=45)
        plt.legend()
        plt.tight_layout()
    elif graph_type == 'pie':
        total_income = df['Income'].sum()
        total_expense = df['Expense'].sum()
        plt.pie([total_income, total_expense], labels=['Total Income', 'Total Expense'], autopct='%1.1f%%', colors=['#3498DB', '#E74C3C'])
        plt.title('Income vs Expense (Pie Chart)')
        plt.tight_layout()
    elif graph_type == 'hist':
        plt.hist(df['Income'], bins=8, alpha=0.7, label='Income', color='#1a237e')
        plt.hist(df['Expense'], bins=8, alpha=0.7, label='Expense', color='#fbc02d')
        plt.xlabel('Amount')
        plt.ylabel('Frequency')
        plt.title('Income & Expense Distribution (Histogram)')
        plt.legend()
        plt.tight_layout()
    elif graph_type == 'area':
        plt.fill_between(df['Month'], df['Income'], label='Income', color='#1a237e', alpha=0.5)
        plt.fill_between(df['Month'], df['Expense'], label='Expense', color='#fbc02d', alpha=0.5)
        plt.xlabel('Month')
        plt.ylabel('Amount')
        plt.title('Income vs Expense (Area Chart)')
        plt.legend()
        plt.xticks(rotation=45)
        plt.tight_layout()
    # Save plot as static image
    plot_path = os.path.join('static', 'plot.png')
    plt.savefig(plot_path)
    plt.close()
    # -----------------------------
    # Summary Statistics
    # -----------------------------
    stats = {
        'highest_income_month': df.loc[df['Income'].idxmax(), 'Month'],
        'lowest_income_month': df.loc[df['Income'].idxmin(), 'Month'],
        'highest_expense_month': df.loc[df['Expense'].idxmax(), 'Month'],
        'lowest_expense_month': df.loc[df['Expense'].idxmin(), 'Month'],
        'avg_income': df['Income'].mean(),
        'avg_expense': df['Expense'].mean()
    }
    # Render results page
    return render_template(
        'results.html',
        stats=stats,
        plot_url=url_for('static', filename='plot.png'),
        data=df.to_dict(orient='records')
    )
@app.route('/month/<month>')
def month_details(month):
    """
    Displays detailed Income/Expense for a specific month.
    - Finds the last uploaded Excel file in uploads/.
    - Extracts the row corresponding to the given month.
    - Passes details to month_details.html.
    """
    # Get the latest uploaded file
    files = os.listdir(app.config['UPLOAD_FOLDER'])
    if not files:
        return redirect(url_for('index'))
    latest_file = max(
        [os.path.join(app.config['UPLOAD_FOLDER'], f) for f in files],
        key=os.path.getctime
    )
    df = pd.read_excel(latest_file)
    # Find the selected month’s data
    month_data = df[df['Month'] == month].to_dict(orient='records')
    if not month_data:
        return f"No data available for {month}."
    return render_template('month_details.html', month=month, details=month_data[0])
# -----------------------------
# Run Application
# -----------------------------
if __name__ == '__main__':
    # Create uploads folder if it doesn’t exist
    if not os.path.exists('uploads'):
        os.makedirs('uploads')
    # Run the app in debug mode (auto reload on changes)
    app.run(debug=True)