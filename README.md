# Irrigation scenarios for the Jhelum–Chenab canal system, Pakistan

Python code and summary data for the figures in this open-access paper:

> Khan, M.M.; Sarwar, M.K.; Rashid, M.; Asif, M.S.; Haider, S. Assessment of optimization scenarios using WEAP model for irrigation water management: A case study of Jhelum-Chenab command irrigation system. *Agricultural Water Management* 2026, 330, 110397. https://doi.org/10.1016/j.agwat.2026.110397

The study used the Water Evaluation and Planning (WEAP) model to compare ways of reducing the irrigation shortfall in 13 canal commands in Punjab. **The WEAP model itself is not included.** This repository holds the summary results and the code that plots them.

## Run it

```
pip install -r requirements.txt
python make_figures.py
```

The figures are saved in `figures/`. The script also prints the average yearly totals for the whole system.

## Main result

Better field application efficiency (scenarios 2A and 2B) reduced the irrigation shortfall most. Changing the crop pattern (5A and 5B) raised crop market value most, but did not reduce the shortfall.

![Change in irrigation shortfall and crop market value for each scenario](figures/scenarios.png)

| Scenario | Change tested |
|---|---|
| 1A, 1B, 1C | Seepage losses reduced by 5.25%, 10.5% and 15.75% |
| 2A, 2B | Application efficiency improved by 5% and 10% |
| 3A, 3B, 3C | Groundwater pumpage increased by 6%, 9% and 12% |
| 4A, 4B | Canal capacity increased by 5% and 10% |
| 5A, 5B | Wheat and sugarcane area reduced by 5% and 10% and given to other crops |
| 6 | Supply and demand priorities changed |

The paper also tests scenario 7, which combines these measures. It is not part of this comparison.

## Water balance

![Irrigation requirement, irrigation applied and shortfall by canal command, 2021 to 2023](figures/water_balance.png)

## Data

| File | Content |
|---|---|
| `data/canal_year.csv` | Requirement, irrigation applied, shortfall, canal and groundwater irrigation, precipitation and crop evapotranspiration for each canal command, 2021–2023 |
| `data/groundwater_pumpage.csv` | Estimated groundwater pumpage for each canal command |
| `data/scenarios.csv` | Average change in shortfall and market value for each scenario |

Volumes are in billion cubic metres (BCM). Requirement minus irrigation applied can differ from the listed shortfall by up to 0.4 BCM for a single canal command.

Canal commands: CBDC Central Bari Doab, ESC Eastern Sadiqia, FWC Fordwah, LBDC Lower Bari Doab, LCC Lower Chenab, LDC Lower Dipalpur, LJC Lower Jhelum, MRLC Marala Ravi Link, UBC & QC Upper Bahawal and Qaim, UCC Upper Chenab, UDC Upper Dipalpur, UJC Upper Jhelum, UPC Upper Pakpattan.

The crop production records used to calibrate the model came from the Crop Reporting Services, Agriculture Department, Punjab, and are not included. If you have similar data, save it as `data/crop_production.csv` with the columns `crop, period, canal, simulated, observed`, and the script will calculate R², RMSE and NSE.

## Citation

Please cite the paper above if you use this code or data. GitHub's **Cite this repository** button gives the reference.
