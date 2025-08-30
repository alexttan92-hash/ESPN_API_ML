# NFL Data Collection Script

This script collects NFL game data and player statistics from the ESPN API to build a comprehensive dataset for machine learning and analysis.

## Features

- **Game Data Collection**: Fetches game results, scores, betting lines, and game metadata
- **Player Statistics**: Collects detailed player stats across multiple categories:
  - Passing (completions, attempts, yards, TDs, interceptions, sacks)
  - Rushing (attempts, yards, average, TDs, longest run)
  - Receiving (receptions, yards, average, TDs, longest catch, targets)
  - Defensive (total tackles, solo tackles, sacks, tackles for loss, passes defended, interceptions, TDs)
  - Kicking (field goals made/attempted, longest FG, extra points made/attempted, kicking points)
  - Punting (punts, yards, average, inside 20, longest punt)
- **Team Aggregation**: Aggregates individual player stats into team totals
- **Data Merging**: Combines game data with team statistics for analysis
- **Rate Limiting**: Built-in delays to respect API limits

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage
Run the script to collect data for the default year range (2000-2001):
```bash
python nfl_data_collector.py
```

### Custom Year Range
Modify the `build_master_dataset()` function call in the script:
```python
df_master = build_master_dataset(start_year=2010, end_year=2023)
```

## Output

The script generates a CSV file `nfl_master_dataset_demo.csv` containing:
- Game information (teams, scores, dates, betting lines)
- Team statistics (aggregated from player stats)
- Home/away team performance metrics
- Win/loss indicators

## Data Structure

The final dataset includes:
- **Game metadata**: game_id, season, week, date, status
- **Team information**: home_team, away_team, home_score, away_score
- **Betting data**: favorite, spread, over_under
- **Team statistics**: All aggregated player stats for both home and away teams
- **Outcome**: home_win (1 if home team won, 0 if away team won)

## API Endpoints Used

- **Scoreboard**: `https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard`
- **Game Summary**: `https://site.api.espn.com/apis/site/v2/sports/football/nfl/summary`

## Notes

- The script includes rate limiting (0.5 second delay between requests)
- Data is collected for weeks 1-21 (regular season + playoffs)
- Missing data is handled gracefully with NaN values
- The demo version collects data for 2000-2001 season only

## Future Enhancements

- Add support for more seasons
- Include additional statistics categories
- Add data validation and error handling
- Implement incremental updates
- Add data visualization capabilities
