# FINAL PANDAS TEST - 15 QUESTIONS WITH SOLUTIONS
# Beginner-friendly student version
#
# Before running:
# 1. Install pandas: pip install pandas
# 2. Keep your dataset CSV in the same folder as this Python file.
# 3. Change the input file name below to your actual CSV file name.
#
# Assumption:
# The CSV contains these columns:
# political_leader, country_long, continent, military_rank, city, currency
#
# The code assumes political_leader contains a four-digit year somewhere
# in the text, for example: "Narendra Modi 2014".
# If your dataset uses a different format, adjust the year extraction pattern.


import pandas as pd

# Load dataset
df = pd.read_csv("billionaires.csv")

# Question 1: Extract only the first name of each political leader
# into a column named leader_first_name.
df["leader_first_name"] = (
    df["political_leader"]
    .fillna("")
    .astype(str)
    .str.strip()
    .str.split()
    .str[0]
)
df.loc[df["political_leader"].isna(), "leader_first_name"] = pd.NA


# Question 2: Extract the four-digit year from political_leader
# into power_start_year. Preserve missing values safely.
df["power_start_year"] = pd.to_numeric(
    df["political_leader"].astype("string").str.extract(r"(\d{4})", expand=False),
    errors="coerce"
).astype("Int64")


# Question 3: Calculate years_in_power using 2026.
df["years_in_power"] = 2026 - df["power_start_year"]


# Question 4: Create leader_experience:
# Beginner (under 5 years), Intermediate (5-10 years),
# Experienced (above 10 years). Handle missing values.
conditions = [
    df["years_in_power"].isna(),
    df["years_in_power"] < 5,
    df["years_in_power"].between(5, 10),
    df["years_in_power"] > 10
]
choices = ["Unknown", "Beginner", "Intermediate", "Experienced"]
df["leader_experience"] = pd.Series(
    pd.NA, index=df.index, dtype="object"
)
df.loc[conditions[0], "leader_experience"] = choices[0]
df.loc[conditions[1], "leader_experience"] = choices[1]
df.loc[conditions[2], "leader_experience"] = choices[2]
df.loc[conditions[3], "leader_experience"] = choices[3]


# Question 5: Display all billionaire records where country_long is India.
india_records = df[df["country_long"].astype("string").str.strip().str.lower() == "india"]
print("\nQuestion 5: Billionaire records from India")
print(india_records)


# Question 6: Count billionaire records in each continent.
continent_count = df["continent"].value_counts(dropna=False)
print("\nQuestion 6: Billionaire count in each continent")
print(continent_count)


# Question 7: Find the top 5 countries by billionaire record count.
top_5_countries = df["country_long"].value_counts().head(5)
print("\nQuestion 7: Top 5 countries")
print(top_5_countries)


# Question 8: Create is_top_10_military:
# 1 for military rank 1-10 and 0 otherwise.
# Missing military ranks are treated as 0.
df["is_top_10_military"] = (
    pd.to_numeric(df["military_rank"], errors="coerce")
    .between(1, 10)
    .fillna(False)
    .astype(int)
)


# Question 9: Find leaders whose current tenure started after 2020.
leaders_after_2020 = df[df["power_start_year"] > 2020]
print("\nQuestion 9: Leaders who started after 2020")
print(leaders_after_2020)


# Question 10: Find the continent with the lowest average military rank.
average_rank = (
    df.groupby("continent")["military_rank"]
    .apply(lambda values: pd.to_numeric(values, errors="coerce").mean())
    .dropna()
)
if not average_rank.empty:
    lowest_average_continent = average_rank.idxmin()
    print("\nQuestion 10: Continent with lowest average military rank")
    print(lowest_average_continent, average_rank[lowest_average_continent])
else:
    print("\nQuestion 10: No valid military rank data available")


# Question 11: Create city_country by joining city and country_long
# with a comma and a space.
df["city_country"] = (
    df["city"].fillna("").astype(str).str.strip()
    + ", "
    + df["country_long"].fillna("").astype(str).str.strip()
).str.strip(", ")


# Question 12: Count the number of unique political leader names.
unique_leader_count = df["political_leader"].nunique(dropna=True)
print("\nQuestion 12: Number of unique political leader names")
print(unique_leader_count)


# Question 13: Display all records where currency is USD,
# ignoring case differences.
usd_records = df[
    df["currency"].astype("string").str.strip().str.upper() == "USD"
]
print("\nQuestion 13: Records with USD currency")
print(usd_records)


# Question 14: Create leader_tenure_group:
# Short (under 5), Medium (5-10), Long (above 10),
# and Unknown for missing values.
conditions = [
    df["years_in_power"].isna(),
    df["years_in_power"] < 5,
    df["years_in_power"].between(5, 10),
    df["years_in_power"] > 10
]
choices = ["Unknown", "Short", "Medium", "Long"]
df["leader_tenure_group"] = pd.Series(
    pd.NA, index=df.index, dtype="object"
)
df.loc[conditions[0], "leader_tenure_group"] = choices[0]
df.loc[conditions[1], "leader_tenure_group"] = choices[1]
df.loc[conditions[2], "leader_tenure_group"] = choices[2]
df.loc[conditions[3], "leader_tenure_group"] = choices[3]


# Question 15: Export the final engineered dataset to a new CSV
# file without the DataFrame index.
df.to_csv("final_engineered_dataset.csv", index=False)
print("\nQuestion 15: Final dataset exported successfully!")
print("File name: final_engineered_dataset.csv")
