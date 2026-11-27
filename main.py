import pandas as pd
import plotly.express as px
import streamlit as st
st.set_page_config(page_title='DashVacinas', layout='wide')
df = pd.read_csv('vacinacao_corrigido.csv')
df.fillna(0)
df['date'] = pd.to_datetime(df['date'])
st.title('DASHVACINAS: Um dashboard sobre dados vacinação')
fig1 = px.line(df, x = 'date', y = 'total_vaccinations',
               color = 'location', title = 'Números de vacinados por país')
fig1.update_layout(xaxis_title='Data', yaxis_title='Número de Vacinados',
                   title_font_size=30)
fig1.show()
filtro1 = df.query('location == "BRAZIL" or location == "UNITED STATES" or location == "INDIA"')
fig2 = px.pie(filtro1, values = "people_fully_vaccinated", names = "location")
fig2.show()
filtro2 = df.query('location == "ASIA" or location == "CHINA"')
fig3 = px.histogram(filtro2, x="date", y ="daily_vaccinations", color = 'location', title = 'Pessoas Vacinadas por dia')
fig3.update_layout(xaxis_title = 'Data', yaxis_title = 'Local de Vacinação diária')
fig3.show()
st.plotly_chart(fig1, use_container_width=True)
st.plotly_chart(fig2, use_container_width=True)
st.plotly_chart(fig3, use_container_width=True)
