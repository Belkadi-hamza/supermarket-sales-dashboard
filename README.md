# Supermarket Sales Dashboard

This project is an interactive dashboard built using Streamlit to visualize sales, income, losses, and category breakdowns for a supermarket. The dashboard integrates various charts to provide insights into the supermarket's performance.

## Project Structure

```
supermarket-sales-dashboard
├── src
│   ├── app.py                # Main entry point for the Streamlit application
│   ├── charts                # Contains chart generation modules
│   │   ├── sales.py          # Sales-related charts
│   │   ├── income.py         # Income-related charts
│   │   ├── losses.py         # Loss-related charts
│   │   └── category.py       # Category-specific charts
│   └── utils                 # Utility functions
│       └── data_loader.py    # Data loading and processing functions
├── data
│   └── processed
│       ├── sales.csv         # Processed sales data
│       ├── wholesale.csv      # Processed wholesale data
│       └── loss.csv          # Processed loss data
├── requirements.txt           # Project dependencies
└── README.md                  # Project documentation
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd supermarket-sales-dashboard
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the Streamlit application:
   ```
   streamlit run src/app.py
   ```

## Features

- **Sales Analysis**: Visualize total sales, best-selling products, and sales trends over time.
- **Income Visualization**: Analyze income generated from sales and its evolution.
- **Loss Analysis**: Understand losses incurred and their impact on overall performance.
- **Category Breakdown**: View sales and income distribution by product categories.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.