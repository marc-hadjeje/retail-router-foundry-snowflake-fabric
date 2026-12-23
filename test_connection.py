#!/usr/bin/env python3
"""Test de connexion Snowflake minimal"""
import os

import snowflake.connector

try:
    print("Test de connexion Snowflake...")

    account = os.getenv("SNOWFLAKE_ACCOUNT")
    user = os.getenv("SNOWFLAKE_USER")
    password = os.getenv("SNOWFLAKE_PASSWORD")
    if not all((account, user, password)):
        raise ValueError(
            "Set SNOWFLAKE_ACCOUNT, SNOWFLAKE_USER, and SNOWFLAKE_PASSWORD."
        )

    conn = snowflake.connector.connect(
        account=account,
        user=user,
        password=password
    )

    cursor = conn.cursor()
    cursor.execute("SELECT CURRENT_VERSION()")
    version = cursor.fetchone()[0]

    print(f"SUCCES! Version Snowflake: {version}")

    cursor.close()
    conn.close()

except Exception as e:
    print(f"ERREUR: {str(e)}")
