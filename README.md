# NBA MVP Prospect Analyzer

CompareMVPStats is a Python basketball analytics project that evaluates an NBA player's age-22 season against league-average production and historical MVP benchmarks.

Originally developed to analyze the age-22 seasons of former NBA MVPs, the project has evolved into a scouting tool capable of evaluating current NBA players and young prospects using advanced statistical comparisons. The program automatically scrapes Basketball Reference, computes league averages for the player's corresponding season, and generates visual comparisons across multiple statistical categories.

---

## Features

- Automatically searches Basketball Reference for any NBA player
- Detects the player's age-22 season
- Scrapes season-specific league statistics
- Filters league averages using players with 1000+ minutes played
- Generates side-by-side statistical visualizations
- Evaluates players against custom MVP prospect thresholds

---

## Statistical Comparisons

The program currently supports seven different comparison modules:

### Per 36 Minutes
Compares traditional per-36 statistics including:

- FG / FGA
- 3P / 3PA
- FT / FTA
- Rebounds
- Assists
- Steals
- Blocks
- Turnovers
- Points

---

### Per 100 Possessions

Compares pace-adjusted production including:

- Offensive Rating
- Defensive Rating
- Shooting statistics
- Rebounding
- Playmaking
- Scoring

---

### Advanced Statistics

Analyzes advanced metrics including:

- PER
- True Shooting %
- Usage %
- Assist %
- Turnover %
- Offensive / Defensive Win Shares
- BPM
- VORP
- WS/48

---

### Shooting Profile

Analyzes detailed shot distribution including:

- Shot location frequencies
- Shooting percentages by distance
- Corner three efficiency
- Assisted field goals
- Dunk frequency

---

### League-Adjusted Shooting

Evaluates advanced shooting metrics such as:

- FG+
- 2P+
- 3P+
- eFG+
- TS+
- FTr+
- 3PAr+
- FG Added
- TS Added

---

### Play-by-Play Statistics

Compares advanced play-by-play metrics including:

- On-court +/- per 100 possessions
- Net +/- per 100 possessions
- Bad pass turnovers
- Lost ball turnovers
- Shooting fouls committed
- Shooting fouls drawn
- Offensive fouls
- And-1 opportunities
- Shots blocked

---

### MVP Prospect Thresholds

Compares players against custom benchmarks based on historical MVP age-22 seasons.

Current thresholds include:

- Minimum Minutes Played
- Usage %
- Assist %
- Assist-to-Turnover Ratio
- Player Efficiency Rating (PER)

---

## How It Works

1. Enter the name of any NBA player.
2. The program automatically locates the player's Basketball Reference page.
3. The player's age-22 season is identified.
4. League-wide statistics from that same season are downloaded.
5. League averages are calculated using qualified players (1000+ minutes).
6. Player statistics are compared against league averages.
7. Interactive bar charts are generated for each analysis module.

---

## Technologies Used

- Python
- pandas
- NumPy
- Requests
- BeautifulSoup
- Playwright
- Matplotlib

---

## Project Structure

```
CompareMVPStats/
│
├── screenshots/
├── src/
│   └── main.py
├── requirements.txt
└── README.md
```

---

## Example Visualizations

The program generates labeled bar charts comparing the selected player against league averages for every statistical category.


### Per 36 Comparison

![playerX_age_22_per_36_mins_vs_league_average.png](screenshots%2FplayerX_age_22_per_36_mins_vs_league_average.png)
### Advanced Statistics

![playerX_age_22_advanced_stats_vs_league_average.png](screenshots%2FplayerX_age_22_advanced_stats_vs_league_average.png)
### Shooting Profile

![playerX_age_22_shooting_vs_league_average.png](screenshots%2FplayerX_age_22_shooting_vs_league_average.png)
### Per 100 Possessions

![playerX_age_22_per_100_poss_vs_league_average.png](screenshots%2FplayerX_age_22_per_100_poss_vs_league_average.png)
### Adjusted Shooting

![playerX_age_22_adjusted_shooting_vs_league_average.png](screenshots%2FplayerX_age_22_adjusted_shooting_vs_league_average.png)
### Play-by-Play Metrics

![playerX_age_22_play_by_play_vs_league_average.png](screenshots%2FplayerX_age_22_play_by_play_vs_league_average.png)
### MVP Threshold Analysis

![playerX_age_22_MVP_thresholds.png](screenshots%2FplayerX_age_22_MVP_thresholds.png)

---

## Installation

Clone the repository

```bash
git clone https://github.com/yourusername/CompareMVPStats.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Install Playwright browsers

```bash
playwright install
```

Run the project

```bash
python src/main.py
```

---

## Future Improvements

- Export reports to PDF
- Compare two players simultaneously
- Interactive GUI
- Historical percentile rankings
- Similar player recommendations
- Additional scouting metrics
- Support for playoff statistics
- Allow comparisons for older generations pre-2007
- Improve robustness (program still crashes on some players like Joel Embiid's per 100 possessions)

---

## Technical Challenges

Developing this project required solving several real-world data engineering problems, including:

- Scraping both static and dynamically rendered Basketball Reference tables.
- Flattening complex multi-level HTML table headers.
- Standardizing inconsistent column names across multiple datasets.
- Cleaning duplicated table headers.
- Converting scraped text into numerical data suitable for analysis.
- Automatically identifying the correct NBA season corresponding to a player's age-22 season.

## Technical Challenges

Developing this project required solving several real-world data engineering and web scraping challenges.

- Some Basketball Reference tables are dynamically rendered, requiring the use of **Playwright** instead of traditional
HTTP requests to retrieve the complete page content.
- The page HTML contains hidden tables that do not appear on the rendered webpage. To identify the correct datasets, 
I printed and inspected every extracted table to determine the appropriate table indexes before processing the data.
- Several tables used multi-level column headers, requiring me to flatten the DataFrame structure and rename columns 
into a consistent format before analysis.
- Column names were often inconsistent (for example, `Unnamed: 1` representing the `Age` column), so I standardized 
them to create a reliable data processing pipeline.
- Basketball Reference's table organization changed after the project was originally developed, causing many of the 
table indexes to shift. I revisited the scraper, rediscovered the correct table locations, and updated the extraction logic so the program continued to function correctly.

## Author

John De los Angeles

Computer Science Student | Basketball Analytics | Python Developer