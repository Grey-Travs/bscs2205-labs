# %% [markdown]
# # Lab 2: Canteen Food Waste
# **Name:** Travis Lloyd B. Penalosa | **Section:** BSCS2205
#
# Run with:  python Lab2_Canteen_Penalosa.py
# Needs:     pip install pandas matplotlib

# %% [markdown]
# ## 1. Business Understanding
# **Project question:** Which canteen items and which day (Monday or Friday) have
# the most leftover food, so the canteen can prepare less and waste less?
#
# **Success:** The manager knows which items to cut back on and by roughly how much,
# so leftovers and the waste rate go down without running out of food for customers.

# %% [markdown]
# ## 2. Data Understanding

# %% Load the sample data
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "item": ["Rice meal", "Rice meal", "Pancit", "Pancit", "Turon", "Turon",
             "Banana cue", "Banana cue", "Sandwich", "Sandwich"],
    "day": ["Mon", "Fri"] * 5,
    "prepared": [120, 120, 60, 60, 80, 80, 70, 70, 50, 50],
    "sold": [110, 85, 55, 40, 78, 60, 65, 45, 30, 22],
}
df = pd.DataFrame(data)
print(df)

# %% Explore size and columns
print(df.shape)
df.info()

# %% [markdown]
# **Description of the data:** There are 10 rows and 4 columns. `item` is the food
# item, `day` is Monday or Friday, `prepared` is how many were made, and `sold` is how
# many were sold. **Limit:** it covers only two days of a single week, so it may not
# show the normal pattern.

# %% [markdown]
# ## 3. Data Preparation

# %% Add leftover and waste_rate columns
df["leftover"] = df["prepared"] - df["sold"]
df["waste_rate"] = (df["leftover"] / df["prepared"] * 100).round(1)
print(df)

# %% [markdown]
# ## 4. Modeling (simple analysis)

# %% Highest waste rates
print("Top 3 waste rates:")
print(df.sort_values("waste_rate", ascending=False).head(3))

# %% Total leftover per item
leftover_by_item = df.groupby("item")["leftover"].sum().sort_values(ascending=False)
print("\nTotal leftover per item:")
print(leftover_by_item)

# %% Total leftover per day
leftover_by_day = df.groupby("day")["leftover"].sum()
print("\nTotal leftover per day:")
print(leftover_by_day)

# %% Chart
df.groupby("item")["leftover"].sum().sort_values().plot(
    kind="barh", title="Total leftover by item")
plt.xlabel("Leftover (pieces)")
plt.tight_layout()
plt.savefig("leftover_by_item.png")
plt.show()

# %% [markdown]
# ## 5. Evaluation
# Yes, the results answer the question: Sandwich has the most leftovers (48) and Friday
# has far more waste than Monday (128 vs 42). But the data has only two days in one week, so we cannot
# tell if this is a normal pattern or a one-off. Other days, weeks, weather, or school
# events could change the results.

# %% [markdown]
# ## 6. Deployment
# **Recommendation to the manager:** Prepare fewer Sandwiches every day and fewer of all items on
# Fridays, since far more food goes unsold then (Sandwiches had the most leftovers). Then record sales for a few more
# weeks to confirm the pattern before changing the amounts for good.
