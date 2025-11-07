import sqlite3

conn = sqlite3.connect('results.db')
c = conn.cursor()

# ⚠️ Изтрива всички записи от таблицата
c.execute("DELETE FROM results")

conn.commit()
conn.close()

print("✅ Всички резултати са изтрити успешно.")
