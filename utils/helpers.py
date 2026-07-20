#This python file has all the helper functions like sql connector, llm connector to abstract away complexity in our CLI
#interface

import mysql.connector
from google import genai
from config.settings import DB_CONFIG

print(DB_CONFIG)


def llm_response_fetcher(prompt):
    client = genai.Client()

    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=prompt,
    )
    return response.text


def run_sql_query(sql):
    """
    This function executes the generated SQL query
    :param sql:SQL Query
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
