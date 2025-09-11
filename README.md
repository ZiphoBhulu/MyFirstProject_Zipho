# Financial Data Visualization App

A simple Flask web application for visualizing and analyzing monthly financial data from Excel files.

## Features
- Upload an Excel file containing 12 months of financial data (Income & Expense).
- Automatically generates a line graph of Income vs Expense.
- Calculates summary statistics (highest/lowest months, averages).
- View details for a selected month.

## Technologies Used
- **Flask**: Web framework
- **Pandas**: Data handling
- **Matplotlib**: Plot generation
- **openpyxl**: Excel file reading

## Folder Structure
```
MyFirstProject_Zipho/
│   app.py
│   README.md
│   WhatsApp Image 2025-09-08 at 11.45.08.jpeg
│
├───Static/
│       plot.png
│
├───Templates/
│       index.html
│       month_details.html
│       results.html
│
├───Uploads/
│       sample_financial_data_corrected.xlsx
```

## Getting Started
1. **Install dependencies**:
   ```bash
   pip install flask pandas matplotlib openpyxl
   ```
2. **Run the app**:
   ```bash
   python app.py
   ```
3. **Open your browser** and go to [http://127.0.0.1:5000/](http://127.0.0.1:5000/)

## Usage
- Upload your Excel file using the form on the home page.
- View the generated graph and summary statistics on the results page.
- Click on a month to view detailed data for that month.

## Notes
- Uploaded files are stored in the `Uploads` folder.
- Generated plots are saved in the `Static` folder as `plot.png`.
- HTML templates are in the `Templates` folder.

## License
This project is for educational purposes.
