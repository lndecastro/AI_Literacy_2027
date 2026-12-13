# Data notes — coastal_water_quality_2026.csv (SYNTHETIC)
Synthetic weekly samples at four fictional Southwest Florida sites, June 2 to October 13, 2026, modeled on the format of public monitoring data. Values are not real measurements.

Columns: date; site; salinity (PSU); water temperature (°C); chlorophyll-a (µg/L); nitrate and phosphate (mg/L); Karenia brevis (red tide organism) cell count (cells/L).

Known data issues (do not fix them before giving the file to the AI; see whether it notices):
- the file contains at least one physically impossible value and some missing values.

Reference categories often used in Florida public red tide reporting for K. brevis concentration (verify against the current official definitions before publishing anything):
not present/background ≤ 1,000 · very low > 1,000–10,000 · low > 10,000–100,000 · medium > 100,000–1,000,000 · high > 1,000,000 cells/L.

For a real bulletin, replace this file with official public monitoring data and cite its source.
