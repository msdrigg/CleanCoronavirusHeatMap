import plotly.graph_objects as go

import pandas as pd

df = pd.read_csv('https://raw.githubusercontent.com/plotly/datasets/master/2014_ebola.csv')
df.head()

colors = ['rgb(239,243,255)','rgb(189,215,231)','rgb(107,174,214)','rgb(33,113,181)']
months = {6:'June',7:'July',8:'Aug',9:'Sept'}

fig = go.Figure()

fig.update_geos(
    showcounties = True

for i in range(6,10)[::-1]:
    df_month = df.query('Month == %d' %i)
    fig.add_trace(go.Scattergeo(
            lon = df_month['Lon'],
            lat = df_month['Lat'],
            text = df_month['Value'],
            name = months[i],
            marker = dict(
                size = df_month['Value']/50,
                color = colors[i-6],
                line_width = 0
            )))

df_sept = df.query('Month == 9')
fig['data'][0].update(mode='markers+text', textposition='bottom center',
                      text=df_sept['Value'].map('{:.0f}'.format).astype(str)+' '+\
                      df_sept['Country'])

# Inset
fig.update_layout(
    title = go.layout.Title(
        text = 'The Spread of the Coronavirus in South Carolina<br>\
Source: <a href="https://scdhec.gov/infectious-diseases/viruses/coronavirus-disease-2019-covid-19/dhec-news-releases-videos-2019-ncov">\
SCDHEC</a>'),
    geo = go.layout.Geo(
        resolution = 50,
        scope = 'usa',
        showframe = False,
        showcoastlines = True,
        landcolor = "rgb(229, 229, 229)",
        countrycolor = "white" ,
        coastlinecolor = "white",
        center={'lat': 33.6, 'lon': -81.049864},
        projection_type = 'albers usa',
        lonaxis_range= [-84, -79],
        lataxis_range= [ 31, 34 ],
        domain = dict(x = [ 0, 1 ], y = [ 0, 1 ])
    ),
    legend_traceorder = 'reversed'
)


import dash
import dash_core_components as dcc
import dash_html_components as html

app = dash.Dash()
app.layout = html.Div([
    dcc.Graph(figure=fig)
])

app.run_server(debug=True, use_reloader=True, host='0.0.0.0')