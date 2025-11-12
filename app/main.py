import streamlit as st
import pandas as pd
import plotly.express as px

@st.cache_data
def load_clean(path):
    return pd.read_csv(path, parse_dates=['Timestamp'])

st.title("Solar Data Discovery — Quick Dashboard")

countries = st.multiselect("Select countries", ["Benin","Sierra Leone","Togo"], default=["Benin","Sierra Leone","Togo"])
metric = st.selectbox("Metric", ["GHI","DNI","DHI"])

if st.button("Load and show"):
    # paths assumed local data/<country>_clean.csv
    dfs = []
    for c in countries:
        p = f"data/{c.lower().replace(' ','_')}_clean.csv"
        try:
            df = load_clean(p)
            df['country'] = c
            dfs.append(df)
        except FileNotFoundError:
            st.warning(f"{p} not found locally (data/ is gitignored).")
    if dfs:
        df_all = pd.concat(dfs, ignore_index=True)
        fig = px.box(df_all, x='country', y=metric, title=f"{metric} by country")
        st.plotly_chart(fig, use_container_width=True)

        # Top regions table (example using daily avg)
        daily = df_all.set_index('Timestamp').groupby(['country']).resample('D')[metric].mean().reset_index()
        top = daily.groupby('country')[metric].mean().sort_values(ascending=False).reset_index()
        st.dataframe(top.rename(columns={metric: f"avg_{metric}"}))
