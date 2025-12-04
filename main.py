import pandas as pd
from shiny import App, ui, render, reactive
from shiny.render import DataTable
from htmltools import HTML


animals_data = {
    'Animal': ['African Elephant', 'Giraffe', 'Lion', 'Cheetah', 'Grizzly Bear',
               'Horse', 'Blue Whale', 'Human', 'Dolphin', 'Gorilla'],
    'Weight_kg': [6000, 1200, 190, 72, 360,
                  500, 140000, 70, 150, 160],
    'Height_cm': [320, 550, 120, 90, 240,
                  160, 900, 170, 100, 170],
    'Max_Age_years': [70, 25, 15, 12, 25,
                      30, 90, 80, 50, 40],
    'Max_Speed_kmh': [40, 50, 80, 120, 56,
                      70, 50, 45, 60, 40],
    'Habitat': ['Savanna', 'Savanna', 'Savanna', 'Savanna', 'Forest',
                'Grassland', 'Ocean', 'Various', 'Ocean', 'Forest']
}

df = pd.DataFrame(animals_data)

# Convert numeric columns to object dtype to allow string edits without warnings
df = df.astype({
    'Weight_kg': 'object',
    'Height_cm': 'object',
    'Max_Age_years': 'object',
    'Max_Speed_kmh': 'object'
})

app_ui = ui.page_fluid(
    ui.h2("Animal Data Explorer"),
    ui.output_data_frame("animals_table"),
    ui.tags.style(HTML("""
        .tooltip-max, .tooltip-min {
            position: relative;
            cursor: help;
        }
        .tooltip-max::after {
            content: "max value";
            position: absolute;
            bottom: 100%;
            left: 50%;
            transform: translateX(-50%);
            background-color: #333;
            color: white;
            padding: 5px 10px;
            border-radius: 4px;
            white-space: nowrap;
            opacity: 0;
            pointer-events: none;
            transition: opacity 0.3s;
            font-size: 12px;
            z-index: 1000;
        }
        .tooltip-min::after {
            content: "min value";
            position: absolute;
            bottom: 100%;
            left: 50%;
            transform: translateX(-50%);
            background-color: #333;
            color: white;
            padding: 5px 10px;
            border-radius: 4px;
            white-space: nowrap;
            opacity: 0;
            pointer-events: none;
            transition: opacity 0.3s;
            font-size: 12px;
            z-index: 1000;
        }
        .tooltip-max:hover::after, .tooltip-min:hover::after {
            opacity: 1;
        }
    """))
)


def server(input, output, session):
    @render.data_frame
    def animals_table():
        numeric_cols = ['Weight_kg', 'Height_cm',
                        'Max_Age_years', 'Max_Speed_kmh']

        def calculate_styles(data):
            # Convert numeric columns to proper numeric types
            data_copy = data.copy()
            for col in numeric_cols:
                data_copy[col] = pd.to_numeric(data_copy[col], errors='coerce')

            styles = []
            for col in numeric_cols:
                col_data = data_copy[col]
                min_idx = col_data.idxmin()
                max_idx = col_data.idxmax()

                styles.append({
                    "rows": [min_idx],
                    "cols": [col],
                    "style": {"background-color": "#ffcccc", "font-weight": "bold"},
                    "class": "tooltip-min"
                })

                styles.append({
                    "rows": [max_idx],
                    "cols": [col],
                    "style": {"background-color": "#ccffcc", "font-weight": "bold"},
                    "class": "tooltip-max"
                })
            return styles

        return DataTable(df, styles=calculate_styles, editable=True)


app = App(app_ui, server)
