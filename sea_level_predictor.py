import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv("boilerplate-sea-level-predictor\epa-sea-level.csv")

    # Create scatter plot
    plt.scatter(df["Year"],df["CSIRO Adjusted Sea Level"])

    # Create first line of best fit
    slope, intercept, r_value, p_value, std_err = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    years = pd.Series(range(1880, 2051))
    line = slope * years + intercept
    plt.plot(years, line, 'r', label="best fit line")

    # Create second line of best fit
    df_recent = df[df["Year"] >= 2000]
    slope_recent, intercept_recent, _, _, _ = linregress(df_recent["Year"], df_recent["CSIRO Adjusted Sea Level"])
    years_recent = pd.Series(range(2000, 2051))
    line_recent = slope_recent * years_recent + intercept_recent
    plt.plot(years_recent, line_recent, 'g', label="second best fit")

    # Add labels and title
    plt.scatter(df["Year"],df["CSIRO Adjusted Sea Level"])
    plt.xlabel("Year")
    plt.ylabel("CSIRO Adjusted Sea Level")
    plt.title("Sea Level Predictor")
    plt.grid(True)
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()