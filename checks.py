def check_sqli(response_text):
    sql_errors = [
        "sql syntax",
        "mysql",
        "syntax error",
        "ora-",
        "sqlite"
    ]

    for error in sql_errors:
        if error.lower() in response_text.lower():
            return True
    return False


def check_xss(response_text, payload):
    return payload.lower() in response_text.lower()
