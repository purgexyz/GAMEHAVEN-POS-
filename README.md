# GAMEHAVEN POS System

A feature-rich Point of Sale (POS) system built with Python and CustomTkinter, designed for a gaming periphery store.

## Features

- **Modern GUI**: Built using `customtkinter` with the beautiful `forest-dark` theme.
- **Secure Authentication**: User login and registration with SHA-256 password hashing.
- **Inventory Management**: View, add stock, and change prices of products dynamically.
- **Order Checkout**: Process sales, calculate change, and deduct from inventory.
- **PDF Receipts & Summaries**: Automatically generates PDF receipts for individual customers and broad sales summaries using `reportlab`.
- **Database Integrated**: Powered by a local MySQL database via `PyMySQL`.

## Project Structure

```
├── main.py              # Main application entry point
├── database.py          # Database queries and utility functions
├── config.py            # Configuration file for environment variables
├── requirements.txt     # Python dependencies
├── .env.example         # Template for environment configuration
├── products.sql         # Seed data and schema definition
├── assets/              # UI graphics and images
├── forest-dark/         # CustomTkinter theme assets
├── Records/             # Runtime folder (Orders, Receipts, Sales)
└── README.md            # Project documentation
```

## Requirements

- Python 3.8+
- Local MySQL Server (e.g., XAMPP, WAMP, or standalone MySQL)
- Required Python libraries listed in `requirements.txt`

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/gamehaven-pos.git
   cd gamehaven-pos
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Setup the `.env` file:
   ```bash
   cp .env.example .env
   ```
   Edit `.env` to match your local MySQL credentials.

## Database Setup

1. Open your MySQL interface (e.g., phpMyAdmin, MySQL Workbench).
2. Create a database named `Products` (matching `DB_NAME` in your `.env`).
3. Import the `products.sql` file to set up the `account` and `products` tables.
4. Ensure your server is running on `localhost` before starting the application.

## How to Run

Execute the main script:
```bash
python main.py
```

## Default Hardware/Assets

If `forest-dark.tcl` or `assets` folder is missing/moved, the program will crash on startup as it requires the UI dependencies. Leave them intact.

## License

MIT License
