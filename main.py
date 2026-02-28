#Начало уже готового блока кода для того, чтобы было в какой БД работать, чтсто для теста взял слуйчаную из csv

import sqlite3, csv

DB = "demo.db"
TABLE = "employees"
CSV_PATH = "employees.csv"

conn = sqlite3.connect(DB)
conn.row_factory = sqlite3.Row
cur = conn.cursor()

# создаём таблицу
cur.execute(f"""
CREATE TABLE IF NOT EXISTS {TABLE}(
  id INTEGER PRIMARY KEY,
  name TEXT,
  dept TEXT,
  salary INTEGER,
  city TEXT
)
""")
conn.commit()

# очищаем и импортируем CSV
cur.execute(f"DELETE FROM {TABLE}")
with open(CSV_PATH, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    cur.executemany(
        f"INSERT INTO {TABLE}(id,name,dept,salary,city) VALUES (?,?,?,?,?)",
        [(r["id"], r["name"], r["dept"], r["salary"], r["city"]) for r in reader]
    )
conn.commit()

print("Готово: CSV импортирован в SQLite таблицу employees")

#Конец технической части подготовки к лабе

#1) Выводим столбик по зарплате:
col = "salary"
order = "DESC"   # ASC или DESC
cur.execute(f"SELECT {col} FROM {TABLE} ORDER BY {col} {order}")
print([row[0] for row in cur.fetchall()])

#2) Вывод диапазона строк по id:

id_from, id_to = 4, 6
cur.execute(f"SELECT * FROM {TABLE} WHERE id BETWEEN ? AND ? ORDER BY id", (id_from, id_to))
for r in cur.fetchall():
    print(dict(r))

#3) Удаление диапазона строк по id:
id_from, id_to = 8, 9
cur.execute(f"DELETE FROM {TABLE} WHERE id BETWEEN ? AND ?", (id_from, id_to))
conn.commit()
print("Удалено строк:", cur.rowcount)

#4) Вывод структуры таблицы например прагма:
cur.execute(f"PRAGMA table_info({TABLE})")
for r in cur.fetchall():
    print(tuple(r))
#5) Вывод строки, где в конкретном столбце есть конкретное значение6) Удаление таблицы
column = "dept"
value = "IT"
cur.execute(f"SELECT * FROM {TABLE} WHERE {column} = ?", (value,))
for r in cur.fetchall():
    print(dict(r))


#7) Добавление и удаление нового столбца:
cur.execute(f"ALTER TABLE {TABLE} ADD COLUMN note TEXT")
conn.commit()
print("Столбец note добавлен")
cur.execute(f"PRAGMA table_info({TABLE})")
print([tuple(r) for r in cur.fetchall()])
cur.execute(f"ALTER TABLE {TABLE} DROP COLUMN note")
conn.commit()
print("Столбец note удалён")

#8) Экспорт и импорт таблицы в CSV:
import csv

export_path = "employees_export.csv"

cur.execute(f"SELECT * FROM {TABLE}")
rows = cur.fetchall()
headers = rows[0].keys() if rows else []

with open(export_path, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(headers)
    for r in rows:
        w.writerow([r[h] for h in headers])

print("Экспорт готов:", export_path)

import_path = "employees_export.csv"

cur.execute(f"DELETE FROM {TABLE}")

with open(import_path, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    cur.executemany(
        f"INSERT INTO {TABLE}(id,name,dept,salary,city) VALUES (?,?,?,?,?)",
        [(r["id"], r["name"], r["dept"], r["salary"], r["city"]) for r in reader]
    )

conn.commit()
print("Импорт выполнен в существующую таблицу")

#6, но перенес в конец, чтобы всё работало и заново не создавать) Удаление таблицы:
cur.execute(f"DROP TABLE IF EXISTS {TABLE}")
conn.commit()
print("Таблица удалена")