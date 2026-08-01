import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="IPL Cricket Data Analytics", layout="wide")
st.title("🏏 IPL Cricket Data Analytics")

# STEP 1: CREATE SAMPLE DATASET
data = {
    "Player": [
        "Virat", "Rohit", "Dhoni", "Gill", "Surya",
        "Virat", "Rohit", "Dhoni", "Gill", "Surya"
    ],
    "Team": [
        "RCB", "MI", "CSK", "GT", "MI",
        "RCB", "MI", "CSK", "GT", "MI"
    ],
    "Runs": [
        82, 45, 30, 95, 60,
        70, 100, 40, 88, 72
    ],
    "Balls": [
        50, 30, 25, 55, 35,
        45, 60, 20, 50, 40
    ],
    "Wickets": [
        0, 0, 1, 0, 0,
        0, 0, 2, 0, 0
    ],
    "Year": [
        2024, 2024, 2024, 2024, 2024,
        2025, 2025, 2025, 2025, 2025
    ],
    "Result": [
        "Win", "Lose", "Win", "Win", "Lose",
        "Win", "Win", "Lose", "Win", "Win"
    ]
}

# CREATE DATAFRAME
df = pd.DataFrame(data)

st.subheader("📋 IPL Data")
st.dataframe(df, use_container_width=True)

# STEP 2: STRIKE RATE CALCULATION
df["Strike_Rate"] = (df["Runs"] / df["Balls"]) * 100
st.subheader("⚡ Strike Rate")
st.dataframe(df[["Player", "Runs", "Balls", "Strike_Rate"]], use_container_width=True)

# STEP 3: HIGHEST RUN SCORERS
st.subheader("🏆 Top Run Scorers")
top_runs = df.groupby("Player")["Runs"].sum().sort_values(ascending=False)
st.dataframe(top_runs, use_container_width=True)

# STEP 4: BEST STRIKE RATE
st.subheader("💥 Best Strike Rate")
best_sr = df.groupby("Player")["Strike_Rate"].mean().sort_values(ascending=False)
st.dataframe(best_sr, use_container_width=True)

# STEP 5: TEAM PERFORMANCE
st.subheader("👥 Team Performance (Total Runs)")
team_runs = df.groupby("Team")["Runs"].sum()
st.dataframe(team_runs, use_container_width=True)

# STEP 6: MATCH WIN ANALYSIS
st.subheader("✅ Match Results (Wins by Team)")
wins = df[df["Result"] == "Win"]["Team"].value_counts()
st.dataframe(wins, use_container_width=True)

# STEP 7: PLAYER RANKING
st.subheader("📊 Player Ranking (by Total Runs)")
ranking = df.groupby("Player")["Runs"].sum().sort_values(ascending=False)
st.dataframe(ranking, use_container_width=True)

# STEP 8: PLAYER PERFORMANCE GRAPH
st.subheader("📈 Player Total Runs Chart")
fig1, ax1 = plt.subplots(figsize=(8, 5))
top_runs.plot(kind='bar', ax=ax1)
ax1.set_title("Player Total Runs")
ax1.set_xlabel("Player")
ax1.set_ylabel("Runs")
st.pyplot(fig1)
fig1.savefig("player_runs_chart.png")
plt.close(fig1)

# STEP 9: TEAM WIN ANALYSIS
st.subheader("📈 Team Wins Chart")
fig2, ax2 = plt.subplots(figsize=(8, 5))
wins.plot(kind='bar', ax=ax2, color='green')
ax2.set_title("Team Wins")
ax2.set_xlabel("Team")
ax2.set_ylabel("Number of Wins")
st.pyplot(fig2)
fig2.savefig("team_wins_chart.png")
plt.close(fig2)

# STEP 10: EXPORT REPORT
st.subheader("💾 Export Data")
csv = df.to_csv(index=False).encode('utf-8')
st.download_button(
    label="Download analysis as CSV",
    data=csv,
    file_name="ipl_analysis_report.csv",
    mime="text/csv"
)
