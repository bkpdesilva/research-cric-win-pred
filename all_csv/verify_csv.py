import pandas as pd

player_stats  = pd.read_csv(r'C:\Users\ASUS\Desktop\Research_cricPred\e15-4yp-cricket-analysis\code\Outcome Prediction\all_csv\player_stats.csv') 
match_lineups = pd.read_csv(r'C:\Users\ASUS\Desktop\Research_cricPred\e15-4yp-cricket-analysis\code\Outcome Prediction\all_csv\match_lineups.csv')
match_index   = pd.read_csv(r'C:\Users\ASUS\Desktop\Research_cricPred\e15-4yp-cricket-analysis\code\Outcome Prediction\all_csv\match_index.csv')

print('=== player_stats ===')
print(f'Shape: {player_stats.shape}')
print(player_stats[['player','batting_avg','strike_rate',
                     'bowling_economy','bowling_avg',
                     'recent_bat_avg','recent_bowl_econ']].head(10).to_string(index=False))

print('\n=== match_lineups ===')
print(f'Shape: {match_lineups.shape}')
print(match_lineups.head(3).to_string(index=False))

print('\n=== match_index ===')
print(f'Shape: {match_index.shape}')
print(match_index.head(3).to_string(index=False))

print('\n=== Result distribution ===')
print(match_lineups['result'].value_counts())

print('\n=== Teams present ===')
print(match_lineups['team'].value_counts().head(15))