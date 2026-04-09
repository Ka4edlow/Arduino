import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix

# Читаємо великий датасет частинами
df_iter = pd.read_csv("US_Accidents_March23.csv", chunksize=500000)
df = pd.concat(df_iter)

# Виправлення часу: видаляємо зайві ".000000000"
df['Start_Time'] = pd.to_datetime(df['Start_Time'].astype(str).str.replace(r'\.000000000','', regex=True), errors='coerce')
df['End_Time'] = pd.to_datetime(df['End_Time'].astype(str).str.replace(r'\.000000000','', regex=True), errors='coerce')

# Додаємо рік та день тижня
df['Year'] = df['Start_Time'].dt.year
df['DayOfWeek'] = df['Start_Time'].dt.day_name()

# --- АНАЛІЗ ---

# 1. Статистика по роках
year_stats = df['Year'].value_counts().sort_index()
print("Аварії по роках:\n", year_stats)

# 2. Статистика по штатах
state_stats = df['State'].value_counts()
print("Кількість аварій по штатах:\n", state_stats.head(10))

# 3. Дні тижня
day_stats = df['DayOfWeek'].value_counts()
print("Аварії по днях тижня:\n", day_stats)

# --- ВІЗУАЛІЗАЦІЯ ---

# Heatmap по штатах
plt.figure(figsize=(14, 8))
state_counts = df['State'].value_counts().reset_index()
state_counts.columns = ['State', 'Accidents']

sns.barplot(data=state_counts, x='Accidents', y='State', palette='Reds')
plt.title('Heatmap: Кількість аварій по штатах США')
plt.xlabel('Кількість аварій')
plt.ylabel('Штат')
formatter = mticker.FuncFormatter(lambda x, _: f'{x/1e6:.2f} млн')
plt.gca().xaxis.set_major_formatter(formatter)
plt.tight_layout()
plt.show()

# Графік по роках
plt.figure(figsize=(12, 6))
year_stats.plot(kind='bar', color='blue')
plt.title('Кількість аварій по роках')
plt.xlabel('Рік')
plt.ylabel('Кількість аварій')
formatter = mticker.FuncFormatter(lambda y, _: f'{y/1e6:.2f} млн')
plt.gca().yaxis.set_major_formatter(formatter)
plt.tight_layout()
plt.show()

# Графік по днях тижня
plt.figure(figsize=(10, 6))
day_stats.plot(kind='bar', color='green')
plt.title('Кількість аварій по днях тижня')
plt.xlabel('День тижня')
plt.ylabel('Кількість аварій')
formatter = mticker.FuncFormatter(lambda y, _: f'{y/1e6:.2f} млн')
plt.gca().yaxis.set_major_formatter(formatter)
plt.tight_layout()
plt.show()

# --- ML-МОДЕЛЬ ---

# Беремо останні 100 000 записів
df_ml = df.tail(100000)

# Вибираємо ознаки стану доріг
features = ['Bump','Crossing','Junction','Traffic_Signal','Roundabout','Railway','Stop']
X = df_ml[features].fillna(0).astype(int)

# Цільова змінна - Severity (1-4)
y = df_ml['Severity'].fillna(1).astype(int)

# Розділяємо на train/test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Навчаємо модель
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Оцінка
y_pred = model.predict(X_test)
print("\n--- ML Аналіз ---")
print("Classification Report:\n", classification_report(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

# Важливість ознак
importances = model.feature_importances_
plt.figure(figsize=(10,6))
sns.barplot(x=features, y=importances, palette="Blues")
plt.title("Важливість ознак стану доріг для прогнозу аварій")
plt.ylabel("Важливість")
plt.xlabel("Ознака")
plt.tight_layout()
plt.show()
