import plotly.graph_objects as go

# -----------------------------
# Risk Gauge
# -----------------------------
def create_gauge(probability):

    value = probability * 100

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=value,

            title={
                "text":"Diabetes Risk"
            },

            gauge={
                "axis":{"range":[0,100]},

                "bar":{
                    "color":"royalblue"
                },

                "steps":[

                    {
                        "range":[0,30],
                        "color":"#10B981"
                    },

                    {
                        "range":[30,70],
                        "color":"#F59E0B"
                    },

                    {
                        "range":[70,100],
                        "color":"#EF4444"
                    }

                ]
            }
        )
    )

    fig.update_layout(
        height=420,
        margin=dict(l=20,r=20,t=50,b=20)
    )

    return fig


# -----------------------------
# Probability Chart
# -----------------------------
def probability_chart(probability):

    healthy=(1-probability)*100
    diabetic=probability*100

    fig=go.Figure()

    fig.add_bar(
        x=["Healthy"],
        y=[healthy]
    )

    fig.add_bar(
        x=["Diabetes"],
        y=[diabetic]
    )

    fig.update_layout(

        title="Prediction Probability",

        yaxis_title="Probability (%)",

        height=400
    )

    return fig