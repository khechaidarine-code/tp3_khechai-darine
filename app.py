import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title='Dashboard – Exoplanètes', page_icon='🪐', layout='wide')
st.title('🪐 Dashboard : Méthodes de détection des exoplanètes')
st.caption('TP3 – Analyse des périodes orbitales, masses, distances et découvertes par méthode.')
URL = 'https://raw.githubusercontent.com/mwaskom/seaborn-data/master/planets.csv'

@st.cache_data
def load_data():
    return pd.read_csv(URL)

try:
    raw = load_data()
except Exception as e:
    st.error("Impossible de charger les données. Vérifiez votre connexion Internet.")
    st.exception(e)
    st.stop()

df = raw.drop_duplicates().copy()
df['groupe_methode'] = np.where(df['method'] == 'Transit', 'Transit', np.where(df['method'] == 'Radial Velocity', 'Vitesse radiale', 'Autres'))
df['log_periode'] = np.log10(df['orbital_period'].where(df['orbital_period'] > 0))
df['log_masse'] = np.log10(df['mass'].where(df['mass'] > 0))

st.sidebar.header('Filtres')
methods = st.sidebar.multiselect('Méthodes de détection', sorted(df['method'].dropna().unique()), default=sorted(df['method'].dropna().unique()))
years = st.sidebar.slider('Années de découverte', int(df.year.min()), int(df.year.max()), (int(df.year.min()), int(df.year.max())))
d = df[df['method'].isin(methods) & df['year'].between(years[0], years[1])]

c1,c2,c3,c4 = st.columns(4)
c1.metric('Exoplanètes (filtrées)', f'{len(d):,}')
c2.metric('Période médiane', f"{d['orbital_period'].median():.1f} jours" if d['orbital_period'].notna().any() else 'N/D')
c3.metric('Masse médiane', f"{d['mass'].median():.2f} M♃" if d['mass'].notna().any() else 'N/D')
c4.metric('Années couvertes', f'{years[0]}–{years[1]}')

st.subheader('1. Distribution des périodes orbitales')
period = d.dropna(subset=['log_periode'])
fig, ax = plt.subplots(figsize=(9,4),tick_labels=groups)
ax.hist(period['log_periode'], bins=30, edgecolor='black', alpha=.75)
ax.set_xlabel('log10(Période orbitale en jours)'); ax.set_ylabel('Nombre de planètes'); ax.grid(alpha=.2)
st.pyplot(fig); plt.close(fig)

st.subheader('2. Période orbitale selon la méthode de détection')
groups = ['Transit','Vitesse radiale','Autres']
vals = [period.loc[period.groupe_methode == g, 'log_periode'].dropna() for g in groups]
fig, ax = plt.subplots(figsize=(9,4.5)); ax.boxplot(vals, tick_labels=groups)
ax.set_ylabel('log10(Période orbitale en jours)'); ax.grid(axis='y', alpha=.2)
st.pyplot(fig); plt.close(fig)
st.dataframe(period.groupby('groupe_methode')['orbital_period'].agg(['count','median','mean']).round(2), use_container_width=True)

st.subheader('3. Relation entre masse et période orbitale')
scatter = d.dropna(subset=['log_masse','log_periode'])
fig, ax = plt.subplots(figsize=(9,4.5))
for g, sub in scatter.groupby('groupe_methode'):
    ax.scatter(sub.log_periode, sub.log_masse, alpha=.55, s=20, label=g)
ax.set_xlabel('log10(Période orbitale en jours)'); ax.set_ylabel('log10(Masse en masses de Jupiter)'); ax.legend(); ax.grid(alpha=.2)
st.pyplot(fig); plt.close(fig)

st.subheader('4. Nombre de découvertes par année et méthode')
counts = pd.crosstab(d['year'], d['groupe_methode']).reindex(columns=groups, fill_value=0)
st.bar_chart(counts)

st.subheader('5. Corrélations entre variables numériques')
num = d[['number','orbital_period','mass','distance','year']].corr().round(2)
st.dataframe(num, use_container_width=True)

st.subheader('Données filtrées')
st.dataframe(d, use_container_width=True)
st.download_button('Télécharger les données filtrées (CSV)', d.to_csv(index=False).encode('utf-8'), 'exoplanetes_filtrees.csv', 'text/csv')
st.info('Interprétation : les différences observées entre méthodes reflètent notamment leurs biais de détection. Elles ne démontrent pas une relation causale.')
