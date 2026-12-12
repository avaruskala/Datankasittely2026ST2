import dash_ag_grid as dag
from dash import Dash, Input, Output, callback, dcc, html

from .database import list_languages, list_licenses, load_data

df = load_data()

app = Dash()

app.layout = [
    html.Div(children="Most starred GitHub repositories"),
    html.Hr(),
    html.Div(
        [
            html.Div("Language"),
            dcc.Dropdown(
                options=list_languages(),
                value="All",
                id="filter-language",
            ),
        ],
    ),
    html.Div(
        [
            html.Div("License"),
            dcc.Dropdown(
                options=list_licenses(),
                value="All",
                id="filter-license",
            ),
        ],
    ),
    dag.AgGrid(
        rowData=df.to_dict("records"),
        id="data_table",
        columnDefs=[
            {
                "field": i,
            }
            for i in df.columns
        ],
        dashGridOptions={"sideBar": "filters"},
    ),
]


@callback(
    Output("data_table", "rowData"),
    Input(component_id="filter-language", component_property="value"),
    Input(component_id="filter-license", component_property="value"),
)
def filter_data(language, license):
    df = load_data()

    if language != "All":
        df = df.filter(cond=df["language"] == language)

    if license != "All":
        df = df.filter(cond=df["license"] == license)

    return df.to_dict("records")


def main():
    app.run(debug=True)
