import pandas as pd
import streamlit as st
import traceback


def load_data():
    df = pd.read_excel("Aircrashupdated1_fixed.xlsx")
    return df
try:

    df = load_data()

    st.title("Air Crashes Data Analysis Dashboard")


    # filters
    filters = {
    "Year": df["Year"].unique(),
    "Quarter": df["Quarter"].unique(),
    "Month": df["Month"].unique(),
    "Country/Region": df["Country/Region"].unique(),
    "Aircraft Manufacturer": df["Aircraft Manufacturer"].unique(),
    "Operator": df["Operator"].unique()
    }

    selected_filters = {}

    # generate multi-select widgets dynamically
    for key, options in filters.items():
        selected_filters[key] = st.sidebar.multiselect(key, options)

    # take a copy of the data
    filtered_df = df.copy()

    # apply filter selection to data
    for key, selected_values in selected_filters.items():
        if selected_values:
            filtered_df = filtered_df[filtered_df[key].isin(selected_values)]

    # Calculate KPIs
    total_fatalities_air = filtered_df["Fatalities (air)"].sum()
    total_survivors = filtered_df["Survivors"].sum()
    total_aboard = filtered_df["Aboard"].sum()

    # Display KPIs
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Fatalities (Air)", f"{total_fatalities_air:,}")
    with col2:
        st.metric("Total Survivors", f"{total_survivors:,}")
    with col3:
        st.metric("Total Aboard", f"{total_aboard:,}")

    # Show your table below
    st.dataframe(filtered_df)

    st.write("### Analysis Findings")

    # RQ1
    st.write("#### 1. Aircraft manufacturers with the highest number of fatal crashes")
    temp_1 = df.groupby("Aircraft Manufacturer")["Total Fatalities"].sum().reset_index()
    temp_1 = temp_1.sort_values(by="Total Fatalities", ascending=False).head(10)

    st.dataframe(temp_1)

    # Chart
    import altair as alt
    chart_1 = alt.Chart(temp_1).mark_bar().encode(
        x=alt.X("Total Fatalities:Q", title="Total Fatalities"),
        y=alt.Y("Aircraft Manufacturer:N", sort='-x'),
        color=alt.Color("Aircraft Manufacturer:N", legend=None)
    ).properties(height=250)

    st.altair_chart(chart_1, use_container_width=True)


    # RQ2
    st.write("#### 2. Seasonal patterns in crash frequency (by quarter)")
    temp_2 = df["Quarter"].value_counts().reset_index()
    temp_2.columns = ["Quarter", "Number of Crashes"]
    temp_2 = temp_2.sort_values("Quarter") 

    st.dataframe(temp_2)

    chart_2 = alt.Chart(temp_2).mark_bar().encode(
        x=alt.X("Quarter:N", title="Quarter"),
        y=alt.Y("Number of Crashes:Q"),
        color=alt.Color("Quarter:N", legend=None)
    ).properties(height=250)

    st.altair_chart(chart_2, use_container_width=True)


   
    import plotly.express as px

    # RQ3
    st.write("#### 3. Countries/Regions with the most air crashes (Map)")
    temp_3 = df["Country/Region"].value_counts().reset_index()
    temp_3.columns = ["Country/Region", "Number of Crashes"]

    st.dataframe(temp_3)

    # Create map
    fig = px.choropleth(
    temp_3,
    locations="Country/Region",      
    locationmode="country names",    
    color="Number of Crashes",       
    color_continuous_scale="Reds",   
    title="Air Crashes by Country/Region",
    )

    st.plotly_chart(fig, use_container_width=True)


    # RQ4
    st.write("#### 4. Percentage of crashes: Military vs Civilian operators")

    # Calculate percentage
    temp_4 = df["Operator_Type"].value_counts(normalize=True).reset_index()
    temp_4.columns = ["Operator Type", "Percentage"]
    temp_4["Percentage"] = temp_4["Percentage"] * 100
    temp_4["Percentage"] = temp_4["Percentage"].round(2)  # Round to 2 decimals
    temp_4["Percentage_str"] = temp_4["Percentage"].astype(str) + "%"  # For display

    # Show table with percentage symbols
    st.dataframe(temp_4[["Operator Type", "Percentage_str"]])

    # Chart with percentage labels in tooltip
    import altair as alt
    chart_4 = alt.Chart(temp_4).mark_arc(innerRadius=50).encode(
        theta=alt.Theta("Percentage:Q"),
        color=alt.Color("Operator Type:N"),
        tooltip=["Operator Type", "Percentage_str"]
    ).properties(height=300)

    st.altair_chart(chart_4, use_container_width=True)


    # RQ5
    st.write("#### 5. Trend in total fatalities over time")
    temp_5 = df.groupby("Year")["Total Fatalities"].sum().reset_index()

    st.dataframe(temp_5)

    chart_5 = alt.Chart(temp_5).mark_line(point=True).encode(
        x=alt.X("Year:O", title="Year"),
        y=alt.Y("Total Fatalities:Q"),
        tooltip=["Year", "Total Fatalities"]
    ).properties(height=250)

    st.altair_chart(chart_5, use_container_width=True)


    # RQ6
    st.write("#### 6. Total number of Military vs Civilian crashes")
    temp_6 = df["Operator_Type"].value_counts().reset_index()
    temp_6.columns = ["Operator Type", "Number of Crashes"]

    st.dataframe(temp_6)

    chart_6 = alt.Chart(temp_6).mark_bar().encode(
        x=alt.X("Number of Crashes:Q"),
        y=alt.Y("Operator Type:N", sort='-x'),
        color=alt.Color("Operator Type:N", legend=None)
    ).properties(height=250)

    st.altair_chart(chart_6, use_container_width=True)


    # RQ7
    st.write("#### 7. Countries/Regions with the highest number of survivors")
    temp_7 = df.groupby("Country/Region")["Survivors"].sum().reset_index()
    temp_7 = temp_7.sort_values(by="Survivors", ascending=False)

    st.dataframe(temp_7)

    chart_7_dot = alt.Chart(temp_7.head(10)).mark_circle(size=150).encode(
        x=alt.X("Survivors:Q"),
        y=alt.Y("Country/Region:N", sort='-x'),
        color=alt.Color("Country/Region:N", legend=None),
        tooltip=["Country/Region", "Survivors"]
    )
    st.altair_chart(chart_7_dot.properties(height=300), use_container_width=True)


    # RQ8
    st.write("#### 8. Ground fatalities by country/region")
    temp_8 = df.groupby("Country/Region")["Ground"].sum().reset_index()
    temp_8 = temp_8.sort_values(by="Ground", ascending=False)

    st.dataframe(temp_8)

    fig = px.treemap(
        temp_8.head(10),
        path=["Country/Region"],
        values="Ground",
        color="Ground",
        color_continuous_scale="Reds",
        title="Top 10 Countries/Regions by Ground Fatalities"
    )
    st.plotly_chart(fig, use_container_width=True)


    # RQ9
    st.write("#### 9. Correlation between number aboard and total fatalities")
    temp_9 = df[["Aboard", "Total Fatalities"]].dropna()

    st.dataframe(temp_9)

    chart_9 = alt.Chart(temp_9).mark_circle(size=60).encode(
        x=alt.X("Aboard:Q"),
        y=alt.Y("Total Fatalities:Q"),
        tooltip=["Aboard", "Total Fatalities"]
    ).properties(height=250)

    st.altair_chart(chart_9, use_container_width=True)


    # Define tropical countries (approximate, based on location near the equator)
    tropical_countries = [
        "Nigeria", "Brazil", "Indonesia", "Philippines", "Thailand", "India", "Kenya", "Colombia",
        "Ecuador", "Malaysia", "Peru", "Vietnam", "Sri Lanka", "Papua New Guinea", "Venezuela",
        "Congo", "Democratic Republic of the Congo", "Gabon", "Uganda", "Tanzania", "Bangladesh",
        "Myanmar", "Honduras", "Costa Rica", "Panama", "El Salvador", "Nicaragua", "Guatemala",
        "Laos", "Cambodia", "Maldives", "Brunei", "Paraguay", "Suriname", "Guyana", "Belize",
        "Fiji", "Solomon Islands", "Samoa", "Tonga"
    ]

    # Create Climate_Zone column
    df["Climate_Zone"] = df["Country/Region"].apply(
        lambda x: "Tropical" if str(x).strip() in tropical_countries else "Non-Tropical"
    )

    # RQ10
    # Ensure numeric values
    st.write("#### 10. Total fatalities in tropical vs non-tropical climates")
    temp_10 = df.groupby("Climate_Zone")["Total Fatalities"].sum().reset_index()

    st.dataframe(temp_10)

    temp_10["Total Fatalities"] = pd.to_numeric(temp_10["Total Fatalities"], errors="coerce")

    chart_10 = alt.Chart(temp_10).mark_arc().encode(
        theta=alt.Theta("Total Fatalities:Q"),
        color=alt.Color("Climate_Zone:N"),
        tooltip=["Climate_Zone", "Total Fatalities"]
    ).properties(height=300)

    # Display chart in Streamlit
    st.altair_chart(chart_10, use_container_width=True)


except Exception as e:
    st.error("Error: check error details")

    with st.expander("Error Details"):
        st.code(str(e))
        # st.code (traceback.format.exc())
    