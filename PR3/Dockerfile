# Використовуємо офіційний образ SQLite
FROM nouchka/sqlite3:latest

# Робоча директорія всередині контейнера
WORKDIR /data

# Створюємо порожню базу
RUN sqlite3 energy.db "VACUUM;"

# Тримати контейнер живим
CMD ["tail", "-f", "/dev/null"]