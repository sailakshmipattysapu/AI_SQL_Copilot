import os
from sqlalchemy import create_engine, text, inspect
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

def get_db_engine(db_prefix):
    """Creates a SQLAlchemy engine with Multi-Statement support enabled explicitly."""
    user = os.getenv(f"{db_prefix}_USER")
    password = os.getenv(f"{db_prefix}_PASS")
    host = os.getenv(f"{db_prefix}_HOST")
    name = os.getenv(f"{db_prefix}_NAME")
    
    url = f"mysql+pymysql://{user}:{password}@{host}/{name}"
    
    # We pass client_flag=2 here to ensure the driver allows semicolons
    return create_engine(
        url, 
        connect_args={"client_flag": 2}
    )

def get_schema(db_prefix):
    """Fetches the table and column structure."""
    try:
        engine = get_db_engine(db_prefix)
        inspector = inspect(engine)
        schema_info = ""
        for table_name in inspector.get_table_names():
            columns = inspector.get_columns(table_name)
            col_names = [f"{c['name']} ({c['type']})" for c in columns]
            schema_info += f"Table: {table_name}\nColumns: {', '.join(col_names)}\n\n"
        return schema_info if schema_info else "No tables found."
    except Exception as e:
        return f"Database Error: {str(e)}"

def execute_query(db_prefix, sql):
    """Executes SQL scripts, including those with multiple statements."""
    engine = get_db_engine(db_prefix)
    # Using 'begin()' ensures a transaction; if one part fails, everything rolls back.
    with engine.begin() as conn:
        clean_sql = sql.strip()
        
        # If the script contains multiple statements (has semicolons), 
        # we treat it as an execution block rather than a simple data read.
        if clean_sql.upper().startswith("SELECT") and ";" not in clean_sql[:-1]:
            return pd.read_sql(text(sql), conn)
        else:
            # For CREATE + INSERT, or other multi-statement scripts
            conn.execute(text(sql))
            return "✅ Script executed and changes committed successfully!"