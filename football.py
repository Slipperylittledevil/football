# ===== [IMPORTS] =====
import pandas as pd
import matplotlib.pyplot as plt

# ===== [STEP 2] Load the dataset and drop missing values =====
df = pd.read_csv('results.csv')
df = df.dropna()

# ===== [STEP 3] Exploring the dataset =====
tuple_count       = len(df)                        # number of rows (tuples)
unique_tournaments = df['tournament'].nunique()    # number of unique tournaments
unique_teams       = pd.concat([df['home_team'], df['away_team']]).nunique()  # unique team names

print("Number of tuples (rows):", tuple_count)
print("Number of unique tournaments:", unique_tournaments)
print("Number of unique team names:", unique_teams)

# ===== [STEP 4] Convert date to timestamps, count 2018 matches =====
df['date'] = pd.to_datetime(df['date'])            # string -> datetime objects
matches_2018 = (df['date'].dt.year == 2018).sum()  # rows whose year is 2018
print("Number of matches in 2018:", matches_2018)

# ===== [STEP 5] Team statistics: home win / loss / draw =====
def home_result(row):
    if row['home_score'] > row['away_score']:
        return 'Win'
    elif row['home_score'] < row['away_score']:
        return 'Loss'
    else:
        return 'Draw'

df['home_result'] = df.apply(home_result, axis=1)  # new column, one label per match
result_counts = df['home_result'].value_counts()   # counts of Win / Loss / Draw

print("\nHome team results:")
print(result_counts)

# ===== [STEP 6] Visualization: two pie charts =====
# Pie chart of home win/loss/draw
plt.figure()
result_counts.plot.pie(autopct='%1.1f%%', title='Home Team: Win / Loss / Draw')
plt.ylabel('')
plt.show()

# Pie chart of the neutral column (Hint: one line with pandas)
plt.figure()
df['neutral'].value_counts().plot.pie(autopct='%1.1f%%', title='Neutral Venue?')
plt.ylabel('')
plt.show()