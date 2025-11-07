import sqlite3

conn = sqlite3.connect('results.db')
c = conn.cursor()

c.execute("DELETE FROM results WHERE name = ?", ("Борислав Пашов",))

conn.commit()
conn.close()

print("✅ Резултатите на избрания ученик са изтрити.")
