# Asymmetrical Analytical Dashboard

This project demonstrates how to build a complex, professional-grade data dashboard entirely within Python using
matplotlib. Moving beyond standard, symmetrical subplots, this dashboard utilizes GridSpec to create a multi-faceted,
asymmetrical layout that handles overlapping metrics, diverse chart types, and custom visual styling.

## Features

- **Asymmetrical Grid Layout:** Utilizes matplotlib.gridspec.GridSpec to construct a layout where primary visualizations
  span
  multiple columns or rows, establishing a clear visual hierarchy.


- **Overlaid Twin Axes:** Combines bar charts and line graphs on the same spatial footprint using twinx(), allowing
  direct
  comparison of metrics with different scales (e.g., Temperature and Rainfall) without clutter.


- **Multi-Chart Integration:** Seamlessly integrates temporal data, histograms for distribution tracking, and
  color-mapped
  scatter plots into a single cohesive figure.


- **Professional Styling:** Implements custom hex color palettes, removes unnecessary chart spines for a cleaner
  aesthetic,
  and uses conditional color mapping to add a third dimension to 2D scatter plots.

## Prerequisites

This script requires Python 3.x and the following standard data science libraries:

``` 
pip install matplotlib numpy

```

### Usage

Simply run the Python script to generate and display the dashboard. The script includes a synthetic data generator, so
no external CSV or database connections are required out of the box.

```
python dashboard.py

```

### Code Structure

The dashboard's layout is managed by a 2x3 grid, defined and populated as follows:

- **Top Row (gs[0, :]):** A wide, spanning subplot displaying the primary climate data. It utilizes twin axes to show
  both
  rainfall (bar) and temperature (line) simultaneously.


- **Bottom Left (gs[1, 0]):** A standard distribution histogram showing emissions frequency. Top and right spines are
  hidden
  to reduce visual noise.


- **Bottom Right (gs[1, 1:]):** A scatter plot spanning the remaining two columns, illustrating the relationship between
  rainfall and emissions, with the markers color-coded by temperature using the plasma colormap.

## Customization Guide

To adapt this dashboard for your own datasets:

- **Grid Dimensions:** Modify the GridSpec(2, 3, ...) initialization to add more rows or columns. Adjust
  height_ratios or
  width_ratios to change the relative size of the grid cells.


- **Data Injection:** Replace the numpy generated arrays in the "Generate Sample Data" section with your own pandas
  DataFrames
  or database queries.


- **Styling:** Update the facecolor in fig.figure() for the background, and change the hex codes in the plot
  functions to
  match your brand or presentation guidelines.

