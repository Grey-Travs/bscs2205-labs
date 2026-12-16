# %% [markdown]
# # Lab 1: My Screen Time This Week
# **Name:** Travis Lloyd B. Penalosa | **Section:** BSCS2205
#
# Run with:  python Lab1_Penalosa.py
# (The "# %%" markers also let VS Code / Spyder / PyCharm run it cell by cell.)
# Needs:  pip install pandas matplotlib

# %% Step 2: introduction
name = "Travis"
print(f"Hi, I'm {name} and this is my first data notebook.")

# %% Step 3: data (REPLACE the hours with YOUR screen time)
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
hours = [5.5, 4.0, 6.0, 3.5, 5.0, 8.0, 7.5]  # <-- your numbers here

print("Total hours:", sum(hours))
print("Average per day:", round(sum(hours) / len(hours), 2))

# %% Step 4: turn the lists into a table
import pandas as pd

df = pd.DataFrame({"day": days, "screen_hours": hours})
print(df)

# %% Step 5: quick summary
print(df.describe())

# %% Step 6: day with the most screen time
top = df.loc[df["screen_hours"].idxmax()]
print(top)

# %% Step 7: bar chart
import matplotlib.pyplot as plt

df.plot(x="day", y="screen_hours", kind="bar",
        title="My screen time this week", legend=False)
plt.ylabel("Hours")
plt.tight_layout()
plt.savefig("screen_time.png")  # saved next to this file
plt.show()                      # opens a window when run locally

# %% Reflection
avg = round(df["screen_hours"].mean(), 2)
print("## Reflection")
print(f"3. Highest day: {top['day']} ({top['screen_hours']} hours). "
      f"Weekly average: {avg} hours/day.")
print("4. (Write in your own words: more or less than expected, and why.)")
print("5. (Write in your own words: one decision you could make from this data.)")
