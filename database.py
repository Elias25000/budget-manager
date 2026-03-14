import sqlite3

def init_db():
    conn = sqlite3.connect("budget.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT CHECK(type IN ('revenu', 'depense')),
            categorie TEXT,
            montant REAL,
            description TEXT,
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def ajouter_transaction(type, categorie, montant, description):
    conn = sqlite3.connect("budget.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO transactions (type, categorie, montant, description)
        VALUES (?, ?, ?, ?)
    """, (type, categorie, montant, description))
    conn.commit()
    conn.close()

def get_transactions():
    conn = sqlite3.connect("budget.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM transactions ORDER BY date DESC")
    results = cursor.fetchall()
    conn.close()
    return results

def get_solde():
    conn = sqlite3.connect("budget.db")
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(montant) FROM transactions WHERE type='revenu'")
    revenus = cursor.fetchone()[0] or 0
    cursor.execute("SELECT SUM(montant) FROM transactions WHERE type='depense'")
    depenses = cursor.fetchone()[0] or 0
    conn.close()
    return revenus, depenses, revenus - depenses
