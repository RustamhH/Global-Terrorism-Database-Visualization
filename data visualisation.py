import kagglehub
path = kagglehub.dataset_download("START-UMD/gtd")
print("Path to dataset files:", path)

import pandas as pd
import matplotlib.pyplot as plt 
import seaborn as sns
df = pd.read_csv(
    path + '\globalterrorismdb_0718dist.csv',
    encoding='ISO-8859-1',
    low_memory=False
)


# iller uzre hadise sayi
yearly = df.groupby("iyear").size()
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(yearly.index, yearly.values)
ax.set_title("Illər üzrə hadisə sayı")
ax.set_xlabel("İl"); ax.set_ylabel("Hadisə")
plt.show()


# regionlar uzre hadise sayi
pivot = df.pivot_table(index="iyear", columns="region_txt",
                       values="eventid", aggfunc="count", fill_value=0)

fig, ax = plt.subplots(figsize=(11, 5))
ax.stackplot(pivot.index, pivot.T.values, labels=pivot.columns)
ax.set_title("Regionlar üzrə hadisə sayı (illərə görə)")
ax.set_xlabel("İl"); ax.set_ylabel("Hadisə")
ax.legend(loc="upper left", fontsize=8)
plt.show()


# hucum novunun illere gore deyismesi
pivot = df.pivot_table(index="iyear", columns="attacktype1_txt",
                       values="eventid", aggfunc="count", fill_value=0)

fig, ax = plt.subplots(figsize=(11, 5))
ax.stackplot(pivot.index, pivot.T.values, labels=pivot.columns)
ax.set_title("Hucum novunun illərə görə deyismesi")
ax.set_xlabel("İl"); ax.set_ylabel("Hadisə")
ax.legend(loc="upper left", fontsize=8)
plt.show()



# en cox hadise olan 10 olke

top10 = df['country_txt'].value_counts().head(10).sort_values(ascending=True)
fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.barh(top10.index, top10.values, color='#c0392b')
ax.bar_label(bars, padding=5, fmt='{:,.0f}')
ax.set_title('ən çox terror hadisəsi baş verən 10 ölkə', fontsize=13, pad=12)
ax.set_xlabel('Hadisə sayı')
plt.show()
