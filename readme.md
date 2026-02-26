# AI SQL Copilot (Multi-DB)

AI SQL Copilot is a Streamlit-based web application that acts as your intelligent database assistant. Powered by **Google Gemini**, it allows users to ask questions in plain English, translates them into MySQL queries, executes them against multiple databases, and returns the results directly in a chat interface.

## Features

- **Natural Language to SQL**: Chat with your database using everyday language. The app uses Google Gemini to write accurate SQL queries based on your prompt.
- **Multi-Database Support**: Seamlessly switch between different databases (e.g., Company Sales, Marketing, Inventory) from the sidebar.
- **Dynamic Schema Awareness**: Automatically fetches the current tables and column structures of the selected database and feeds them to the AI for accurate query generation.
- **Multi-Statement Execution**: Supports running complex scripts with multiple statements separated by semicolons (e.g., `CREATE TABLE ...; INSERT INTO ...;`).
- **Interactive Chat UI**: Maintains chat history, displays the generated SQL, and shows query results as clean, interactive dataframes (using Pandas) or success messages for write operations.

##  Tech Stack

- **Frontend**:[Streamlit](https://streamlit.io/)
- **AI/LLM**:[Google Generative AI (Gemini 1.5)](https://ai.google.dev/)
- **Database ORM/Connector**: SQLAlchemy, PyMySQL
- **Data Manipulation**: Pandas
- **Environment Management**: Python-dotenv

## Prerequisites

Before running this project, ensure you have the following installed:
- Python 3.8 or higher
- A running MySQL Server
- A Google Gemini API Key (Get one [here](https://aistudio.google.com/))

##  Setup & Installation

Follow these steps to run the project locally on your machine.

### 1. Clone the repository
```bash
git clone https://github.com/YourUsername/ai-sql-copilot.git
cd ai-sql-copilot
```
### 2. Create and activate a Virtual Environment
It is highly recommended to use a virtual environment to manage dependencies.

Create virtual environment
 ```bash
python -m venv venv
```
 Activate (Windows)
```bash

venv\Scripts\activate
```
# Activate (macOS/Linux)
```bash
source venv/bin/activate
```
### 3. Install Dependencies
code
```Bash
pip install -r requirements.txt
```
### 4. Setup Environment Variables
This project requires database credentials and an API key to function.
Create a file named .env in the root directory.
Add your MySQL credentials and Gemini API key. Use the format below:
code
```Ini
# Google Gemini API Key
GEMINI_API_KEY=your_gemini_api_key_here

# Database 1: Company Sales
DB1_USER=root
DB1_PASS=your_db_password
DB1_HOST=localhost
DB1_NAME=company_sales_db

# Database 2: Marketing
DB2_USER=root
DB2_PASS=your_db_password
DB2_HOST=localhost
DB2_NAME=marketing_db

# Database 3: Inventory
DB3_USER=root
DB3_PASS=your_db_password
DB3_HOST=localhost
DB3_NAME=inventory_db
```
 Note: NEVER commit your .env file to GitHub. Ensure .env is listed in your .gitignore file.
### 5. Run the Application
Start the Streamlit server:
code
```Bash
streamlit run app.py
```
(Note: If your main Python file is named something else, replace app.py with your file's name).
![alt text](screenshot1.png)
### How to Use
Open the local URL provided by Streamlit in your browser (usually http://localhost:8501).
Use the Sidebar to select which database you want to interact with. You can also view the active database schema here.
In the chat input, type a prompt. 
```Examples:
Show me the top 5 highest-selling products.
```
```
Create a new table called 'employees' with id, name, and salary columns, and insert 3 dummy records.
```
```
How many users signed up last month?
```
The AI will generate the SQL, execute it, and display the result table or execution success message in the chat!
Use the " Clear Chat History" button in the sidebar to reset the conversation.


### Disclaimer
Use with caution! This application executes AI-generated SQL directly against the connected databases. It is highly recommended to use this with test or dummy databases, or ensure the database user credentials provided in the .env file have strict, limited permissions (e.g., Read-Only access if you don't intend to modify data) to prevent accidental data loss.
