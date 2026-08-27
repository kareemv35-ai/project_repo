USGS earthquake data 

Project Overview
1- Extraction: Fetching daily GeoJSON feeds directly from the [USGS Earthquake API](https://earthquake.usgs.gov/).
2- Transformation :
   - Unnesting and flattening spatial coordinates (`longitude`, `latitude`, `depth`) and property attributes.
   - Filtering incomplete entries (records missing geographical coordinates or magnitude values).
   - Enriching data by evaluating risk classification for each seismic event.
3- Loading : Persisting both raw telemetry and enriched data into organized CSV files.

Risk Classification Logic

The dataset is dynamically categorized into risk tiers using the following rules:

| Risk Level | Condition |
| Critical | Magnitude >= 6.0 |
| High | Magnitude >= 4.5 and Depth < 50.0 km |
| Medium | Magnitude >= 3.0 |
| Low | Otherwise |

Signficant Classification Logic 

Significant = 1 , Magnitude >= 5.0 
Significant = 0 , Magnitude < 5.0 

Financial & ROI Analysis

The business value is evaluated by measuring manual operational overhead against the automated execution cost.

ROI = 1 - (n-flagged / n-total) * 100  