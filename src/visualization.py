"""
visualization.py
----------------
Functions for plotting map and precipitation graphs.
"""

import matplotlib.pyplot as plt
import contextily as ctx
import geopandas as gpd

def plot_map(south_carolina_gdf, city_gdf, title="Columbia, South Carolina — City Location"):
    """
    Plot South Carolina map with Columbia city highlighted.
    """
    fig, ax = plt.subplots(figsize=(10, 10))
    south_carolina_gdf = south_carolina_gdf.to_crs(epsg=3857)
    city_gdf = city_gdf.to_crs(epsg=3857)

    south_carolina_gdf.plot(ax=ax, color="#A9CCE3", edgecolor="#1F618D", linewidth=2, label="South Carolina")
    city_gdf.plot(ax=ax, color="gold", markersize=400, alpha=0.5)
    city_gdf.plot(ax=ax, color="red", markersize=120, label="Columbia City")

    ctx.add_basemap(ax, source=ctx.providers.CartoDB.Positron)

    plt.title(f"🗺️ {title}", fontsize=18, weight='bold', color="#154360", pad=25)
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.grid(alpha=0.3)
    plt.legend(loc="lower right", fontsize=12, frameon=True)
    fig.text(0.5, 0.03, "Source: Natural Earth | Copyright: PublicaMundi", 
             fontsize=10, color='gray', ha='center')
    plt.tight_layout()
    plt.show()

def plot_precipitation(precip_df, title="Annual Rainfall in Columbia, SC (2015–2024)"):
    """
    Plot annual precipitation bar + smoothed line graph with peak annotation.
    """
    fig, ax = plt.subplots(figsize=(12,6))
    colors = plt.cm.cool(np.linspace(0.3, 0.8, len(precip_df)))

    # Bars
    ax.bar(precip_df['Year'], precip_df['Precipitation_mm'], color=colors, edgecolor='#1B4F72', linewidth=1.2)

    # Smoothed line
    ax.plot(precip_df['Year'], precip_df['Smoothed'], color='#154360', marker='o', linewidth=3)

    # Fill under curve
    ax.fill_between(precip_df['Year'], precip_df['Smoothed'], color='#AED6F1', alpha=0.3)

    # Title & labels
    ax.set_title(f"🌧️ {title}", fontsize=18, weight='bold', color='#1B4F72', pad=35)
    ax.set_xlabel("Year", fontsize=13)
    ax.set_ylabel("Precipitation (mm)", fontsize=13)
    ax.set_xticks(precip_df['Year'])
    ax.set_xticklabels(precip_df['Year'], rotation=45)
    ax.grid(alpha=0.3, linestyle='--')

    # Annotate peak
    max_row = precip_df.loc[precip_df['Precipitation_mm'].idxmax()]
    ax.annotate(f"Peak: {int(max_row['Precipitation_mm'])} mm ({max_row['Year']})",
                 xy=(max_row['Year'], max_row['Precipitation_mm']),
                 xytext=(max_row['Year']-1, max_row['Precipitation_mm']+30),
                 arrowprops=dict(facecolor='#1B4F72', arrowstyle="->", lw=2),
                 fontsize=12, color='#1B4F72')

    # Legend below plot
    ax.legend(['Smoothed Trend', 'Yearly Total (mm)'], loc='upper center', bbox_to_anchor=(0.5, -0.18), ncol=2, frameon=True, fontsize=12)

    # Source
    fig.text(0.5, 0.03, "Source: Meteostat / PublicaMundi", fontsize=10, color='gray', ha='center')

    plt.tight_layout()
    plt.show()