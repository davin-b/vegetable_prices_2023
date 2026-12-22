## This script and chart show the 5 lowest and 5 highest average price per cup cost of vegetables in 2023.
## The data is from the USDA.gov https://www.ers.usda.gov/data-products/fruit-and-vegetable-prices.
## The most nutrient rich vegetables are often more expensive, with some exceptions.

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

## Import CSV into pandas
data = pd.read_csv("vegetable-prices-2023.csv", encoding="utf-8-sig")

## Combine rows with the same vegetable name before selecting the extremes
vegetable_prices = (
    data.groupby("Vegetable", as_index=False)["AveragePricePerCupEquivalent"]
    .mean()
)

## Find the 5 cheapest and 5 most expensive vegetables
sorted_prices = vegetable_prices.sort_values("AveragePricePerCupEquivalent")
bottom_prices = sorted_prices.head(5).copy()
top_prices = sorted_prices.tail(5).copy()
bottom_prices["PriceGroup"] = "Lowest 5"
top_prices["PriceGroup"] = "Highest 5"
selected_prices = pd.concat([bottom_prices, top_prices])

## Plot both groups in one chart
colors = selected_prices["PriceGroup"].map({
    "Lowest 5": "orange",
    "Highest 5": "red",
    })
plt.figure(figsize=(10, 7))
plt.barh(
    selected_prices["Vegetable"],
    selected_prices["AveragePricePerCupEquivalent"],
    color=colors,
    )
plt.xlabel("Average price per cup equivalent")
plt.ylabel("Vegetable")
plt.title("5 Cheapest and 5 Most Expensive Vegetables in 2023")
plt.legend(
    handles=[
        Patch(color="orange", label="Lowest 5"),
        Patch(color="red", label="Highest 5"),
        ])
plt.tight_layout()
plt.show()