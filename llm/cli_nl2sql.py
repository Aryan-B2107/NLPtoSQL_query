import mysql.connector
from google import genai
from config.settings import DB_CONFIG
import re
# Helper Functions for LLM and DB operations
def llm_response_fetcher(prompt):
    """Generates SQL from a natural language prompt using the LLM model."""
    client = genai.Client()
    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=prompt,
    )
    return response.text

def run_sql_query(sql):
    """
    This function executes the generated SQL query
    :param sql: SQL Query
    :return: fetched Data
    """

    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    cursor.execute(sql)

    try:
        result = cursor.fetchall()
    except:
        result = "Query executed, but no results to fetch"

    conn.commit()
    cursor.close()
    conn.close()
    return result


# CLI: Chat Mode
def chat():
    print("Chat mode activated.")
    while True:
        user_input = input("Describe your query (or type 'exit' to stop chatting): ")
        if user_input.lower() == 'exit':
            break

        # Assuming there's a chat-like response process here
        # For now, we just echo the user's input
        response = llm_response_fetcher("Answer in short:" + user_input)
        print(f"Chat Response: {response}")


# CLI: SQL Query Mode
def make_query():
    print("SQL query mode activated.")
    while True:
        user_input = input("Enter your SQL query description (or type 'exit' to stop): ")
        if user_input.lower() == 'exit':
            break

        # Construct the prompt for the LLM to generate the SQL query
        prompt = SYSTEM_PROMPT + '\n' + user_input
        sql_query = llm_response_fetcher(prompt)

        print(f"{sql_query}\n")

        # Prompt user if they want to execute the generated query
        confirm = input("Do you want to run this query? (yes/no): ").strip().lower()

        if confirm == 'yes':
            try:
                result = run_sql_query(sql_query)
                print("Query Result:\n", result)
            except Exception as e:
                print("Error executing query:", e)
        elif confirm == 'no':
            print("Query not executed.")
        else:
            print("Invalid choice. Please type 'yes' or 'no'.")


# System Prompt (used for context-awareness when generating SQL)
SYSTEM_PROMPT = """
    You are an expert at converting natural language queries to MySQL queries. 

    Following these rules:

    <SCHEMA>
    memberships (
        id INT AUTO_INCREMENT PRIMARY KEY,
        email VARCHAR(100),
        full_name VARCHAR(100),
        phone_number VARCHAR(15),
        program_type VARCHAR(50),
        locality VARCHAR(100),
        membership_length_months INT,
        start_date DATE,
        fees_paid DECIMAL(10,2)
        
    Existing program_type: Fat Loss, Muscle Gain, Personalised Program
    Existing locality: ['Sarang',
                        'Madhuvanti',
                        'Shubhakalyan',
                        'Asawari',
                        'Lalit',
                        'Mangal Bhairav',
                        'Sargam',
                        'Pancham',
                        'Sur',
                        'Rythem']
    </SCHEMA>

    Example row: 49 | wdxc9@sinhgad.edu | Aryan Balikondwar | 657356723567 | Fat Loss | Madhuvanti | 6 | 2025-07-30 | 45134.00

    <RULES>
    1) Thoroughly understand this schema.sql for the memberships table:
    2) Always use only columns present in the <SCHEMA>
    3) Always use correct table names present in the <SCHEMA>
    4) AVOID schema altering queries like "DROP TABLE", generate mostly CRUD queries
    5) Validate DATATYPE before query generation referring to <SCHEMA>
    </RULES>

    Understand the semantic meaning of input prompt, and decide what column names to use from the <SCHEMA> and refer to the 
    <RULES> while generating the query
    
    DO NOT WRAP the output in triple backticks(`), or use 'sql' or any markdown formatting. 
    RETURN PURE SQL QUERY IN RAW TEXT FORMAT
    example output format:
    VALID: SELECT * FROM memberships WHERE program_type = 'Fat Loss';
"""

# Main Program
def main():
    while True:
        print("\nChoose an option:")
        print("1: Chat")
        print("2: Make SQL Query")
        print("Type 'exit' to quit.")

        user_choice = input("Enter your choice (1/2/exit): ").strip()

        if user_choice == 'exit':
            print("Exiting the program.")
            break
        elif user_choice == '1':
            chat()
        elif user_choice == '2':
            make_query()
        else:
            print("Invalid choice, please enter 1, 2, or 'exit'.")


if __name__ == '__main__':
    main()
