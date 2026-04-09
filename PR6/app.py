import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.signal import find_peaks

df_wide = pd.read_csv('Illuminance_Data.csv')

df = pd.melt(df_wide, id_vars=['Time (s)'], 
             value_vars=['Штори (lx)', 'Жалюзі (lx)', 'Плівка (lx)'],
             var_name='Material', value_name='Illuminance (lx)')

df['Material'] = df['Material'].str.replace(' \(lx\)', '', regex=True)

df.dropna(inplace=True)
df['Time (s)'] = pd.to_numeric(df['Time (s)'], errors='coerce')
df['Illuminance (lx)'] = pd.to_numeric(df['Illuminance (lx)'], errors='coerce')

materials = df['Material'].unique()

plt.figure(figsize=(14, 6))
for mat in materials:
    subset = df[df['Material'] == mat]
    plt.plot(subset['Time (s)'], subset['Illuminance (lx)'], label=mat)
plt.title('Зміна освітленості з часом при різних матеріалах затемнення')
plt.xlabel('Час (с)')
plt.ylabel('Освітленість (lx)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

plt.figure(figsize=(12, 6))
sns.histplot(data=df, x='Illuminance (lx)', hue='Material', bins=50, kde=True, palette='Set2', element='step')
plt.title('Розподіл освітленості для різних матеріалів затемнення')
plt.xlabel('Освітленість (lx)')
plt.ylabel('Частота')
plt.tight_layout()
plt.show()

plt.figure(figsize=(14, 6))
for mat in materials:
    subset = df[df['Material'] == mat].copy()
    subset = subset.sort_values('Time (s)')
    subset['Smoothed'] = subset['Illuminance (lx)'].rolling(window=10).mean()
    plt.plot(subset['Time (s)'], subset['Smoothed'], label=f"{mat} (згладжено)")
plt.title('Середній рівень освітленості з часом при затемненні')
plt.xlabel('Час (с)')
plt.ylabel('Освітленість (lx)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

summary = df.groupby('Material')['Illuminance (lx)'].agg(['mean', 'std', 'min', 'max'])
print("Статистики освітленості по матеріалах затемнення:")
print(summary)

plt.figure(figsize=(14, 6))
for mat in materials:
    subset = df[df['Material'] == mat].copy()
    subset = subset.sort_values('Time (s)')
    peaks, _ = find_peaks(subset['Illuminance (lx)'], distance=10)
    plt.plot(subset['Time (s)'], subset['Illuminance (lx)'], label=mat, alpha=0.5)
    plt.plot(subset['Time (s)'].iloc[peaks], subset['Illuminance (lx)'].iloc[peaks], 'o', label=f'{mat} - Піки')
plt.title('Піки освітленості при різних матеріалах затемнення')
plt.xlabel('Час (с)')
plt.ylabel('Освітленість (lx)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
