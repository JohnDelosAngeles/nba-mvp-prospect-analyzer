import pandas as pd
import numpy as np
import requests as requests
from bs4 import BeautifulSoup
import time
import matplotlib.pyplot as plt
from io import StringIO

# Playwright library for dynamic content
from playwright.sync_api import sync_playwright

'''
This project will ask for an MVP Player show their entire stat profile of their age 22 season and compare each stat
to the league average of that season

Pseudocode steps

1. Ask for Player Name and store it into a variable ✅
2. Go to player page ✅
3. Go to age 22 season ✅
4. Extract Per 36 stats from age 22 season ✅
5. Go to url of age 22 season ✅
6. Extract all season data ✅
7. Adjust dataframe so that it only contains player that played over 1000 minutes ✅
8. Get total of each stat in Per 36 table column ✅
9. Find the average of each stat ✅
10. Plot each stat for player and season average against each other
'''
total = 0

mvp_player = input("Hi John, that MVP do you want to inspect today?")

# split the mvp player name into first and last name variables
first_name, last_name = mvp_player.split()

first_two = first_name[:2].lower()
last_one = last_name[:1].lower()
last_five = last_name[:5].lower()

url = f"https://www.basketball-reference.com/players/{last_one}/{last_five}{first_two}01.html"

response = requests.get(url)
time.sleep(3)


def compare_per36(per36_response):  # statically loaded
    if per36_response.status_code == 200:
        soup = BeautifulSoup(per36_response.content, 'html.parser')

        # Acquire per 36 minute stats
        table = soup.find(name='table', id='per_minute_stats')

        if table:
            tables = pd.read_html(url)
            print(f"here are all of the tables on the page: \n")
            for i, table in enumerate(tables):
                print(f"Table {i}: {table.head(3)}")
            df = tables[5]

            df = df[df['Age'] != 'Age']  # removes and potential duplicate headers
            df['Age'] = pd.to_numeric(df['Age'], errors='coerce')  # turns the age column to a numeric value

            # here we collect the age 22 season data into a dataframe
            age_22_df = df[df['Age'] == 22].copy()

            # get season
            season_unfiltered = age_22_df['Season'].values[0]
            season = season_unfiltered[:2] + season_unfiltered[-2:]

            # go to age 22 season page
            # https://www.basketball-reference.com/leagues/NBA_2016_per_minute.html
            season_url = f'https://www.basketball-reference.com/leagues/NBA_{season}_per_minute.html'

            # Extract season data into a dataframe
            season_data_df = pd.read_html(season_url)[0]

            season_data_df['MP'] = pd.to_numeric(season_data_df['MP'], errors="coerce")
            season_data_df['G'] = pd.to_numeric(season_data_df['G'], errors="coerce")
            # Now that you have the season data, filter it, so it only contains players that played over 1000 minutes
            season_data_df = season_data_df[season_data_df['MP'] >= 1000]

            # get the average for each stat in the Per Game table
            cols_to_keep = [
                "FG", "FGA", "FG%", "3P", "3PA", "3P%", "2P", "2PA", "2P%", "eFG%", "FT", "FTA", "FT%", "ORB", "DRB",
                "TRB", "AST", "STL", "BLK", "TOV", "PF", "PTS"
            ]

            season_data_df = season_data_df[cols_to_keep]

            # mp_avg = season_data_df["MP"].mean()
            fg_avg = season_data_df["FG"].mean()
            fga_avg = season_data_df["FGA"].mean()
            fg_percent_avg = season_data_df["FG%"].mean()
            threeP_avg = season_data_df["3P"].mean()
            threePA_avg = season_data_df["3PA"].mean()
            threeP_percent_avg = season_data_df["3P%"].mean()
            twoP_avg = season_data_df["2P"].mean()
            twoPA_avg = season_data_df["2PA"].mean()
            twoP_percent_avg = season_data_df["2P%"].mean()
            eFG_percent_avg = season_data_df["eFG%"].mean()
            ft_avg = season_data_df["FT"].mean()
            fta_avg = season_data_df["FTA"].mean()
            ft_percent_avg = season_data_df["FT%"].mean()
            orb_avg = season_data_df["ORB"].mean()
            drb_avg = season_data_df["DRB"].mean()
            trb_avg = season_data_df["TRB"].mean()
            ast_avg = season_data_df["AST"].mean()
            stl_avg = season_data_df["STL"].mean()
            blk_avg = season_data_df["BLK"].mean()
            tov_avg = season_data_df["TOV"].mean()
            pf_avg = season_data_df["PF"].mean()
            pts_avg = season_data_df["PTS"].mean()

            # plot player vs league average stats in year 22 season
            '''
            1. Add columns to compare
            2. Convert all values in age22df to numerical values
            3. Get the player's row of stats
            4. Place league average values into a list
            5. Plot the data 
            '''
            cols_to_compare = [
                "FG", "FGA", "FG%", "3P", "3PA", "3P%", "2P", "2PA", "2P%", "eFG%", "FT", "FTA", "FT%", "ORB", "DRB",
                "TRB", "AST", "STL", "BLK", "TOV", "PF", "PTS"
            ]
            age_22_df[cols_to_compare] = age_22_df[cols_to_compare].apply(pd.to_numeric, errors='coerce')

            player_stats = age_22_df[cols_to_compare].iloc[0]  # using iloc here turn it from a dataframe to a series

            league_avg_list = [
                fg_avg, fga_avg, fg_percent_avg, threeP_avg, threePA_avg , threeP_percent_avg, twoP_avg , twoPA_avg,
                twoP_percent_avg, eFG_percent_avg, ft_avg, fta_avg, ft_percent_avg, orb_avg, drb_avg,trb_avg, ast_avg,
                stl_avg, blk_avg, tov_avg, pf_avg, pts_avg
            ]

            # plot the data
            x = np.arange(len(cols_to_compare))
            width = 0.35

            fig, ax = plt.subplots(figsize=(20, 8))
            bars1 = ax.bar(x - width/2, player_stats, width, label=mvp_player)
            bars2 = ax.bar(x + width/2, league_avg_list, width, label='League Avg')

            ax.set_ylabel('Stat Value')
            ax.set_title(f'{mvp_player} vs League Average Per 36 Minutes (Age 22 Season)')
            ax.set_xticks(x)
            ax.set_xticklabels(cols_to_compare, rotation=45, ha='right')
            ax.legend()

            for bar in bars1 + bars2:
                height = bar.get_height()
                ax.annotate(f"{height:.2f}",
                            xy=(bar.get_x() + bar.get_width() / 2, height),
                            xytext=(0, 8),
                            textcoords="offset points",
                            ha='center', va='bottom', fontsize=7)

            plt.tight_layout()
            plt.show()

        else:
            print("Table not found!")
    else:
        print("Error: Did not find the url request")
    time.sleep(3)


def compare_advanced(advanced_response):  # statically loaded
    if advanced_response.status_code == 200:
        soup = BeautifulSoup(advanced_response.content, 'html.parser')

        # Acquire advanced stats
        table = soup.find(name='table', id='advanced')

        if table:
            tables = pd.read_html(url)
            '''
            # debugging code
            print(f"🔍 Total tables found: {len(tables)}\n")

            for i, table in enumerate(tables):
                print(f"Table {i} - Shape: {table.shape}")
                print(table.head(3))
                print("-" * 20)
            '''

            df = tables[7]

            df = df[df['Age'] != 'Age']  # removes and potential duplicate headers
            df['Age'] = pd.to_numeric(df['Age'], errors='coerce')  # turns the age column to a numeric value

            # here we collect the age 22 season data into a dataframe
            age_22_df = df[df['Age'] == 22].copy()

            # get season
            season_unfiltered = age_22_df['Season'].values[0]
            season = season_unfiltered[:2] + season_unfiltered[-2:]

            # go to age 22 season page
            # https://www.basketball-reference.com/leagues/NBA_2016_per_minute.html
            season_url = f'https://www.basketball-reference.com/leagues/NBA_{season}_advanced.html'

            # Extract season data into a dataframe
            season_data_df = pd.read_html(season_url)[0]

            # Now that you have the season data, filter it, so it only contains players that played over 1000 minutes
            season_data_df = season_data_df[season_data_df['MP'] >= 1000]

            # get the average for each stat in the Per Game table
            cols_to_keep = [
                "PER", "TS%", "3PAr", "FTr", "ORB%", "DRB%", "TRB%", "AST%", "STL%", "BLK%", "TOV%", "USG%", "OWS",
                "DWS", "WS", "WS/48", "OBPM", "DBPM", "VORP"
            ]

            season_data_df = season_data_df[cols_to_keep]

            # mp_avg = season_data_df["MP"].mean()
            per_avg = season_data_df["PER"].mean()
            ts_avg = season_data_df["TS%"].mean()
            threeP_attempt_rate_avg = season_data_df["3PAr"].mean()
            free_throw_rate_avg = season_data_df["FTr"].mean()
            orb_percent_avg = season_data_df["ORB%"].mean()
            drb_percent_avg = season_data_df["DRB%"].mean()
            trb_percent_avg = season_data_df["TRB%"].mean()
            assist_percent_avg = season_data_df["AST%"].mean()
            steal_percent_avg = season_data_df["STL%"].mean()
            block_percent_avg = season_data_df["BLK%"].mean()
            tov_percent_avg = season_data_df["TOV%"].mean()
            usg_percent_avg = season_data_df["USG%"].mean()
            ows_avg = season_data_df["OWS"].mean()
            dws_avg = season_data_df["DWS"].mean()
            ws_avg = season_data_df["WS"].mean()
            ws_per48_avg = season_data_df["WS/48"].mean()
            obpm_avg = season_data_df["OBPM"].mean()
            dbpm_avg = season_data_df["DBPM"].mean()
            vorp_avg = season_data_df["VORP"].mean()

            # plot player vs league average stats in year 22 season
            '''
            1. Add columns to compare
            2. Convert all values in age22df to numerical values
            3. Get the player's row of stats
            4. Place league average values into a list
            5. Plot the data 
            '''
            cols_to_compare = [
                "PER", "TS%", "3PAr", "FTr", "ORB%", "DRB%", "TRB%", "AST%", "STL%", "BLK%", "TOV%", "USG%", "OWS",
                "DWS", "WS", "WS/48", "OBPM", "DBPM", "VORP"
            ]
            age_22_df[cols_to_compare] = age_22_df[cols_to_compare].apply(pd.to_numeric, errors='coerce')

            player_stats = age_22_df[cols_to_compare].iloc[0]  # using iloc here turn it from a dataframe to a series

            league_avg_list = [
                per_avg, ts_avg, threeP_attempt_rate_avg, free_throw_rate_avg, orb_percent_avg, drb_percent_avg,
                trb_percent_avg, assist_percent_avg, steal_percent_avg, block_percent_avg, tov_percent_avg,
                usg_percent_avg, ows_avg, dws_avg, ws_avg, ws_per48_avg, obpm_avg, dbpm_avg, vorp_avg
            ]

            # plot the data
            x = np.arange(len(cols_to_compare))  # spaces the graph horizontally depending on num of variables
            width = 0.35

            fig, ax = plt.subplots(figsize=(20, 8))  # determines the size of the figure (entire picture)
            bars1 = ax.bar(x - width/2, player_stats, width, label=mvp_player)
            bars2 = ax.bar(x + width/2, league_avg_list, width, label='League Avg')

            ax.set_ylabel('Stat Value')
            ax.set_title(f'{mvp_player} vs League Average Advanced Stats (Age 22 Season)')
            ax.set_xticks(x)
            ax.set_xticklabels(cols_to_compare, rotation=45, ha='right')
            ax.legend()

            for bar in bars1 + bars2:
                height = bar.get_height()
                ax.annotate(f"{height:.2f}",
                            xy=(bar.get_x() + bar.get_width() / 2, height),
                            xytext=(0, 8),
                            textcoords="offset points",
                            ha='center', va='bottom', fontsize=7)

            plt.tight_layout()
            plt.show()

        else:
            print("Table not found!")
    else:
        print("Error: Did not find the url request")
    time.sleep(3)


def compare_shooting(shooting_response):  # dynamically loaded
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, timeout=500000)
        page.wait_for_selector('table#per_poss')
        html = page.content()  # BOOM got the content

        browser.close()  # Close the browser

    df_shooting = pd.read_html(StringIO(html), header=[0])[17]

    '''# debugging code
    print(f"🔍 Total tables found: {len(tables)}\n")

    for i, table in enumerate(tables):
        print(f"Table {i} - Shape: {table.shape}")
        print(table.head(3))
        print("-" * 20)
    '''
    # Need to flatten the multi-header column
    # print("This should print the column names of the table:\n")
    # print(df.columns)
    if isinstance(df_shooting.columns, pd.MultiIndex):
        df_shooting.columns = [col.strip() if not isinstance(grp, str) or 'Unnamed' in grp or pd.isna(grp)
                      else f"{grp.strip()} {col.strip()}" if isinstance(col, str) and col != ""
                      and not pd.isna(col)
                      else grp.strip() for grp, col in df_shooting.columns]
    else:
        df_shooting.columns = [col.strip() for col in df_shooting.columns]

    df_shooting = df_shooting.rename(columns={
        "Unnamed: 0": "Season",
        "Unnamed: 1": "Age",
        "Unnamed: 2": "Team",
        "Unnamed: 3": "Lg",
        "Unnamed: 4": "Pos",
        "Unnamed: 5": "G",
        "Unnamed: 6": "GS",
        "Unnamed: 7": "MP",
        "Unnamed: 8": "FG%",
        "Unnamed: 9": "Dist.",
        "% of FGA by Distance": "% FG 2P",
        "% of FGA by Distance.1": "% FG 0-3",
        "% of FGA by Distance.2": "% FG 3-10",
        "% of FGA by Distance.3": "% FG 10-16",
        "% of FGA by Distance.4": "% FG 16-3P",
        "% of FGA by Distance.5": "% FG 3P",
        "FG% by Distance": "2P FG%",
        "FG% by Distance.1": "0-3 FG%",
        "FG% by Distance.2": "3-10 FG%",
        "FG% by Distance.3": "10-16 FG%",
        "FG% by Distance.4": "16-3P FG%",
        "FG% by Distance.5": "3P FG%",
        "% of FG Ast'd": "% FG Assisted 2P",
        "% of FG Ast'd.1": "% FG Assisted 3P",
        "Dunks": "% FGA Dunks",
        "Dunks.1": "Total Dunks",
        "Corner 3s": "% FGA Corner 3s",
        "Corner 3s.1": "Corner 3%",
        "1/2 Court": "Heaves Attempted",
        "1/2 Court.1": "Heaves Made",
        "Unnamed: 30": "Awards"
    })
    df_shooting = df_shooting[df_shooting['Age'] != 'Age']  # removes and potential duplicate headers
    df_shooting['Age'] = pd.to_numeric(df_shooting['Age'], errors='coerce')  # turns the age column to a numeric value

    # here we collect the age 22 season data into a dataframe
    age_22_df = df_shooting[df_shooting['Age'] == 22].copy()

    # get season
    season_unfiltered = age_22_df['Season'].values[0]
    season = season_unfiltered[:2] + season_unfiltered[-2:]

    # go to age 22 season page
    # https://www.basketball-reference.com/leagues/NBA_2016_per_minute.html
    season_url = f'https://www.basketball-reference.com/leagues/NBA_{season}_shooting.html'

    # Extract season data into a dataframe
    season_data_df = pd.read_html(season_url)[0]  # collects the first table on the page

    season_data_df.columns = [col.strip() if not isinstance(grp, str) or 'Unnamed' in grp or pd.isna(grp)
                  else f"{grp.strip()} {col.strip()}" if isinstance(col, str) and col != ""
                  and not pd.isna(col)
                  else grp.strip() for grp, col in season_data_df.columns]

    print(f"These are the column names of season data: {df_shooting.columns}\n")

    season_data_df = season_data_df.rename(columns={
        "% of FGA by Distance 2P": "% FG 2P",
        "% of FGA by Distance 0-3": "% FG 0-3",
        "% of FGA by Distance 3-10": "% FG 3-10",
        "% of FGA by Distance 10-16": "% FG 10-16",
        "% of FGA by Distance 16-3P": "% FG 16-3P",
        "% of FGA by Distance 3P": "% FG 3P",
        "FG% by Distance 2P": "2P FG%",
        "FG% by Distance 0-3": "0-3 FG%",
        "FG% by Distance 3-10": "3-10 FG%",
        "FG% by Distance 10-16": "10-16 FG%",
        "FG% by Distance 16-3P": "16-3P FG%",
        "FG% by Distance 3P": "3P FG%",
        "% of FG Ast'd 2P": "% FG Assisted 2P",
        "% of FG Ast'd 3P": "% FG Assisted 3P",
        "Dunks %FGA": "% FGA Dunks",
        "Dunks #": "Total Dunks",
        "Corner 3s %3PA": "% FGA Corner 3s",
        "Corner 3s 3P%": "Corner 3%",
        "1/2 Court Att.": "Heaves Attempted",
        "1/2 Court Md.": "Heaves Made"
    })

    # Now that you have the season data, filter it, so it only contains players that played over 1000 minutes
    season_data_df = season_data_df[season_data_df['MP'] >= 1000]

    print(f"These are the column names of season_data: {season_data_df.columns}\n")
    # get the average for each stat in the Per Game table
    cols_to_keep = [
        "FG%",
        "% FG 2P",
        "% FG 0-3",
        "% FG 3-10",
        "% FG 10-16",
        "% FG 16-3P",
        "% FG 3P",
        "2P FG%",
        "0-3 FG%",
        "3-10 FG%",
        "10-16 FG%",
        "16-3P FG%",
        "3P FG%",
        "% FG Assisted 2P",
        "% FG Assisted 3P",
        "% FGA Dunks",
        "% FGA Corner 3s",
        "Corner 3%"
    ]

    season_data_df = season_data_df[cols_to_keep]

    fg_percent_avg = season_data_df["FG%"].mean()
    # fga_distance_avg = season_data_df["Dist."].mean()
    percent_fga2p_avg = season_data_df["% FG 2P"].mean()
    percent_fga0_3_avg = season_data_df["% FG 0-3"].mean()
    percent_fga3_10_avg = season_data_df["% FG 3-10"].mean()
    percent_fga_10_16_avg = season_data_df["% FG 10-16"].mean()
    percent_fga_16_3p_avg = season_data_df["% FG 16-3P"].mean()
    percent_fga_3p_avg = season_data_df["% FG 3P"].mean()
    fg_percent2p_avg = season_data_df["2P FG%"].mean()
    fg_percent_0_3_avg = season_data_df["0-3 FG%"].mean()
    fg_percent3_10_avg = season_data_df["3-10 FG%"].mean()
    fg_percent10_16_avg = season_data_df["10-16 FG%"].mean()
    fg_percent16_3p_avg = season_data_df["16-3P FG%"].mean()
    fg_percent_3p_apg = season_data_df["3P FG%"].mean()
    percent_assisted_2p_avg = season_data_df["% FG Assisted 2P"].mean()
    percent_assisted_3p_avg = season_data_df["% FG Assisted 3P"].mean()
    percent_fga_dunk_avg = season_data_df["% FGA Dunks"].mean()
    # num_of_dunks_avg = season_data_df["Dunks #"].mean()
    percent_3pa_corner3_avg = season_data_df["% FGA Corner 3s"].mean()
    corner3_percent_avg = season_data_df["Corner 3%"].mean()

    # plot player vs league average stats in year 22 season
    '''
    1. Add columns to compare
    2. Convert all values in age22df to numerical values
    3. Get the player's row of stats
    4. Place league average values into a list
    5. Plot the data 
    '''

    age_22_df[cols_to_keep] = age_22_df[cols_to_keep].apply(pd.to_numeric, errors='coerce')

    player_stats = age_22_df[cols_to_keep].iloc[0]  # using iloc here turn it from a dataframe to a series

    league_avg_list = [
        fg_percent_avg, percent_fga2p_avg, percent_fga0_3_avg, percent_fga3_10_avg,
        percent_fga_10_16_avg, percent_fga_16_3p_avg, percent_fga_3p_avg, fg_percent2p_avg, fg_percent_0_3_avg,
        fg_percent3_10_avg, fg_percent10_16_avg, fg_percent16_3p_avg, fg_percent_3p_apg,
        percent_assisted_2p_avg, percent_assisted_3p_avg, percent_fga_dunk_avg,
        percent_3pa_corner3_avg, corner3_percent_avg
    ]

    # plot the data
    x = np.arange(len(cols_to_keep))
    width = 0.35

    fig, ax = plt.subplots(figsize=(20, 8))
    bars1 = ax.bar(x - width/2, player_stats, width, label=mvp_player)
    bars2 = ax.bar(x + width/2, league_avg_list, width, label='League Avg')

    ax.set_ylabel('Stat Value')
    ax.set_title(f'{mvp_player} vs League Average Shooting (Age 22 Season)')
    ax.set_xticks(x)
    ax.set_xticklabels(cols_to_keep, rotation=45, ha='right')
    ax.legend()

    for bar in bars1 + bars2:
        height = bar.get_height()
        ax.annotate(f"{height:.2f}",
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 8),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=7)

    plt.tight_layout()
    plt.show()

    time.sleep(3)


def compare_per_100_poss():  # dynamically loaded
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, timeout=500000)
        page.wait_for_selector('table#per_poss')
        html = page.content()  # BOOM got the content

        browser.close()  # Close the browser

    # check which table you need after dynamically loading content
    tables = pd.read_html(StringIO(html))
    print(f"🔍 Total tables found: {len(tables)}\n")

    '''for i, table in enumerate(tables):
        print(f"Table {i} -- Shape: {table.shape}")
        print(table.head(3))
        print("-" * 20)
    '''

    df_per_100 = tables[9]
    print(f"here is the per 100 table: {df_per_100}")
    df_per_100['Age'] = pd.to_numeric(df_per_100['Age'], errors='coerce')  # make sure age column in numeric
    age_22_df = df_per_100[df_per_100['Age'] == 22].copy()

    season_unfiltered = age_22_df['Season'].values[0]  # .values[0] turns the series into the season value
    season = season_unfiltered[:2] + season_unfiltered[-2:]

    # go to age 22 season page
    season_url = f'https://www.basketball-reference.com/leagues/NBA_{season}_per_poss.html'

    # get the average for each stat in the Per Game table
    cols_to_keep = [
        "FG", "FGA", "FG%", "3P", "3PA", "3P%", "2P", "2PA", "2P%", "eFG%", "FT", "FTA", "FT%", "ORB", "DRB",
        "TRB", "AST", "STL", "BLK", "TOV", "PF", "PTS", "ORtg", "DRtg"
    ]

    df_per_100 = df_per_100[cols_to_keep]

    fg_avg = df_per_100["FG"].mean()
    fga_avg = df_per_100["FGA"].mean()
    fg_percent_avg = df_per_100["FG%"].mean()
    threeP_avg = df_per_100["3P"].mean()
    threePA_avg = df_per_100["3PA"].mean()
    threeP_percent_avg = df_per_100["3P%"].mean()
    twoP_avg = df_per_100["2P"].mean()
    twoPA_avg = df_per_100["2PA"].mean()
    twoP_percent_avg = df_per_100["2P%"].mean()
    eFG_percent_avg = df_per_100["eFG%"].mean()
    ft_avg = df_per_100["FT"].mean()
    fta_avg = df_per_100["FTA"].mean()
    ft_percent_avg = df_per_100["FT%"].mean()
    orb_avg = df_per_100["ORB"].mean()
    drb_avg = df_per_100["DRB"].mean()
    trb_avg = df_per_100["TRB"].mean()
    ast_avg = df_per_100["AST"].mean()
    stl_avg = df_per_100["STL"].mean()
    blk_avg = df_per_100["BLK"].mean()
    tov_avg = df_per_100["TOV"].mean()
    pf_avg = df_per_100["PF"].mean()
    pts_avg = df_per_100["PTS"].mean()
    ortg_avg = df_per_100["ORtg"].mean()
    drtg_avg = df_per_100["DRtg"].mean()

    '''# plot player vs league average stats in year 22 season
    1. Add columns to compare
    2. Convert all values in age22df to numerical values
    3. Get the player's row of stats
    4. Place league average values into a list
    5. Plot the data 
    '''

    age_22_df[cols_to_keep] = age_22_df[cols_to_keep].apply(pd.to_numeric, errors='coerce')

    player_stats = age_22_df[cols_to_keep].iloc[0]  # using iloc here turn it from a dataframe to a series

    league_avg_list = [
        fg_avg, fga_avg, fg_percent_avg, threeP_avg, threePA_avg, threeP_percent_avg, twoP_avg, twoPA_avg,
        twoP_percent_avg, eFG_percent_avg, ft_avg, fta_avg, ft_percent_avg, orb_avg, drb_avg, trb_avg, ast_avg,
        stl_avg, blk_avg, tov_avg, pf_avg, pts_avg, ortg_avg, drtg_avg
    ]

    # plot the data
    x = np.arange(len(cols_to_keep))
    width = 0.35

    fig, ax = plt.subplots(figsize=(20, 8))
    bars1 = ax.bar(x - width/2, player_stats, width, label=mvp_player)
    bars2 = ax.bar(x + width/2, league_avg_list, width, label='League Avg')

    ax.set_ylabel('Stat Value')
    ax.set_title(f'{mvp_player} vs League Average Per 100 Poss (Age 22 Season)')
    ax.set_xticks(x)
    ax.set_xticklabels(cols_to_keep, rotation=45, ha='right')
    ax.legend()

    for bar in bars1 + bars2:
        height = bar.get_height()
        ax.annotate(f"{height:.2f}",
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 8),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=7)

    plt.tight_layout()
    plt.show()


def compare_adj_shooting():  # dynamically loaded
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, timeout=500000)
        page.wait_for_selector('table#adj_shooting')
        html = page.content()  # BOOM got the content

        browser.close()  # Close the browser

    '''# check which table you need after dynamically loading content
    tables = pd.read_html(StringIO(html))
    print(f"🔍 Total tables found: {len(tables)}\n")

    for i, table in enumerate(tables):
        print(f"Table {i} -- Shape: {table.shape}")
        print(table.head(3))
        print("-" * 20)
    '''
    df_adj_shooting = pd.read_html(StringIO(html), header=[0])[13]

    # print("Here is the apperent one line column: ", df_adj_shooting.columns)

    if isinstance(df_adj_shooting.columns, pd.MultiIndex):
        df_adj_shooting.columns = [col.strip() if not isinstance(grp, str) or "Unnamed" in grp or pd.isna(grp)
                                   else f"{grp.strip()} {col.strip()}" if isinstance(col, str) and not pd.isna(col)
                                   and not "Unnamed" in col
                                   else grp.strip() for grp, col in df_adj_shooting.columns]
    else:
        df_adj_shooting.columns = [col.strip() for col in df_adj_shooting.columns]

    df_adj_shooting = df_adj_shooting.rename(columns={
        "League-Adjusted": "FG+",
        "League-Adjusted.1": "2P+",
        "League-Adjusted.2": "3P+",
        "League-Adjusted.3": "eFG+",
        "League-Adjusted.4": "FT+",
        "League-Adjusted.5": "TS+",
        "League-Adjusted.6": "FTr+",
        "League-Adjusted.7": "3PAr+",
        "Added": "FG Added",
        "Added.1": "TS Added"
    })

    print("These are the cols for adjusted shooting stats: ", df_adj_shooting.columns)

    # for some reason basketball reference wanted to name their cols weird name to confuse people so Unnamed: 1 = Age
    df_adj_shooting['Unnamed: 1'] = pd.to_numeric(df_adj_shooting['Unnamed: 1'], errors='coerce')
    df_adj_shooting['Unnamed: 7'] = pd.to_numeric(df_adj_shooting['Unnamed: 7'], errors='coerce')

    age_22_df = df_adj_shooting[df_adj_shooting['Unnamed: 1'] == 22].copy()

    season_unfiltered = age_22_df['Unnamed: 0'].values[0]  # Unnamed: 0 = Season
    season = season_unfiltered[:2] + season_unfiltered[-2:]

    # go to age 22 season page
    season_url = f'https://www.basketball-reference.com/leagues/NBA_{season}_adj_shooting.html'

    season_data_df = pd.read_html(season_url)[0]

    if isinstance(season_data_df.columns, pd.MultiIndex):
        season_data_df.columns = [col.strip() if not isinstance(grp, str) or "Unnamed" in grp or pd.isna(grp)
                                   else f"{grp.strip()} {col.strip()}" if isinstance(col, str) and not pd.isna(col)
                                   and not "Unnamed" in col
                                   else grp.strip() for grp, col in season_data_df.columns]
    else:
        season_data_df.columns = [col.strip() for col in season_data_df.columns]

    season_data_df = season_data_df.rename(columns={
        "League-Adjusted FG+": "FG+",
        "League-Adjusted 2P+": "2P+",
        "League-Adjusted 3P+": "3P+",
        "League-Adjusted eFG+": "eFG+",
        "League-Adjusted FT+": "FT+",
        "League-Adjusted TS+": "TS+",
        "League-Adjusted FTr+": "FTr+",
        "League-Adjusted 3PAr+": "3PAr+",
        "Added FG Add": "FG Added",
        "Added TS Add": "TS Added"
    })
    print("These are the cols for season adj shooting after renaming columns: ", season_data_df.columns)

    # get the average for each stat in the Per Game table
    cols_to_keep = [
        "FG+", "2P+", "3P+", "eFG+", "FT+", "TS+", "FTr+", "3PAr+", "FG Added", "TS Added"
    ]

    # in case you need these: , "League-Adjusted", "League-Adjusted.1", "League-Adjusted.2", "League-Adjusted.3",
    #         "League-Adjusted.4", "League-Adjusted.5", "League-Adjusted.6", "League-Adjusted.7", "Added.1"

    # convert columns to numeric values
    # df_adj_shooting["FG Added"] = pd.to_numeric(df_adj_shooting["FG Added"], errors='coerce')
    # df_adj_shooting["TS Added"] = pd.to_numeric(df_adj_shooting["TS Added"], errors='coerce')

    '''three_percent_avg = df_adj_shooting["Shooting %.2"].mean()
    eFG_percent_avg = df_adj_shooting["Shooting %.3"].mean()
    ft_percent_avg = df_adj_shooting["Shooting %.4"].mean()
    ts_avg = df_adj_shooting["Shooting %.5"].mean()
    ft_rate_avg = df_adj_shooting["Shooting %.6"].mean()
    three_rate_avg = df_adj_shooting["Shooting %.7"].mean()
    '''
    la_fg_avg = season_data_df["FG+"].mean()
    la_two_avg = season_data_df["2P+"].mean()
    la_three_avg = season_data_df["3P+"].mean()
    la_efg_avg = season_data_df["eFG+"].mean()
    la_ft_avg = season_data_df["FT+"].mean()
    la_ts_avg = season_data_df["TS+"].mean()
    la_ftr_avg = season_data_df["FTr+"].mean()
    la_3par_avg = season_data_df["3PAr+"].mean()
    added_fg_avg = season_data_df["FG Added"].mean()
    added_ts_avg = season_data_df["TS Added"].mean()

    '''# plot player vs league average stats in year 22 season
    1. Add columns to compare
    2. Convert all values in age22df to numerical values
    3. Get the player's row of stats
    4. Place league average values into a list
    5. Plot the data 
    '''

    age_22_df[cols_to_keep] = age_22_df[cols_to_keep].apply(pd.to_numeric, errors='coerce')
    # age_22_df.dropna(subset=cols_to_keep, inplace=True)

    player_stats = age_22_df[cols_to_keep].iloc[0]  # using iloc here turn it from a dataframe to a series

    league_avg_list = [
        la_fg_avg, la_two_avg, la_three_avg, la_efg_avg, la_ft_avg, la_ts_avg, la_ftr_avg, la_3par_avg, added_fg_avg,
        added_ts_avg
    ]

    # plot the data
    x = np.arange(len(cols_to_keep))
    width = 0.35

    fig, ax = plt.subplots(figsize=(20, 8))
    bars1 = ax.bar(x - width / 2, player_stats, width, label=mvp_player)
    bars2 = ax.bar(x + width / 2, league_avg_list, width, label='League Avg')

    ax.set_ylabel('Stat Value')
    ax.set_title(f'{mvp_player} vs League Average Adj Shooting (Age 22 Season)')
    ax.set_xticks(x)
    ax.set_xticklabels(cols_to_keep, rotation=45, ha='right')
    ax.legend()

    for bar in bars1 + bars2:
        height = bar.get_height()
        ax.annotate(f"{height:.2f}",
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 8),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=7)

    plt.tight_layout()
    plt.show()


def compare_pbp():  # dynamically loaded
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, timeout=500000)
        page.wait_for_selector('table#pbp_stats')
        html = page.content()  # BOOM got the content

        browser.close()  # Close the browser

    '''# check which table you need after dynamically loading content
    tables = pd.read_html(StringIO(html))
    print(f"🔍 Total tables found: {len(tables)}\n")

    for i, table in enumerate(tables):
        print(f"Table {i} -- Shape: {table.shape}")
        print(table.head(3))
        print("-" * 20)
    '''
    # Get player play by play career table
    df_pbp = pd.read_html(StringIO(html), header=[0])[15]

    # print("Here is the apparent one line column: ", df_adj_shooting.columns)

    if isinstance(df_pbp.columns, pd.MultiIndex):
        df_pbp.columns = [col.strip() if not isinstance(grp, str) or "Unnamed" in grp or pd.isna(grp)
                                   else f"{grp.strip()} {col.strip()}" if isinstance(col, str) and not pd.isna(col)
                                   and not "Unnamed" in col
                                   else grp.strip() for grp, col in df_pbp.columns]
    else:
        df_pbp.columns = [col.strip() for col in df_pbp.columns]

    # Rename the columns
    df_pbp = df_pbp.rename(columns={
        "Unnamed: 0": "Season",
        "Unnamed: 1": "Age",
        "Unnamed: 2": "Team",
        "Unnamed: 3": "Lg",
        "Unnamed: 4": "Pos",
        "Unnamed: 5": "G",
        "Unnamed: 6": "GS",
        "Unnamed: 7": "MP",
        "Position Estimate": "PG%",
        "Position Estimate.1": "SG%",
        "Position Estimate.2": "SF%",
        "Position Estimate.3": "PF%",
        "Position Estimate.4": "C%",
        "+/- Per 100 Poss": "+/- Per 100 Possessions (On court)",
        "+/- Per 100 Poss.1": "+/- Net Per 100 Possessions",
        "Turnovers": "Bad Pass Turnovers",
        "Turnovers.1": "Lost Ball Turnovers",
        "Fouls Committed": "Shooting Fouls Committed",
        "Fouls Committed.1": "Offensive Fouls Committed",
        "Fouls Drawn": "Shooting Fouls Drawn",
        "Fouls Drawn.1": "Offensive Fouls Drawn",
        "Misc.": "Points Generated on Assists",
        "Misc..1": "And1's",
        "Misc..2": "FG's Blocked",
        "Unnamed: 24": "Awards"
    })
    print("These are the cols for pbp stats: ", df_pbp.columns)

    # Convert Age and Minutes played to numeric values
    df_pbp['Age'] = pd.to_numeric(df_pbp['Age'], errors='coerce')
    df_pbp['MP'] = pd.to_numeric(df_pbp['MP'], errors='coerce')

    # Extract age 22 data from player
    age_22_df = df_pbp[df_pbp['Age'] == 22].copy()

    season_unfiltered = age_22_df['Season'].values[0]
    season = season_unfiltered[:2] + season_unfiltered[-2:]

    # go to age 22 season page
    season_url = f'https://www.basketball-reference.com/leagues/NBA_{season}_play-by-play.html'

    # Extract season data into a dataframe
    season_data_df = pd.read_html(season_url)[0]

    if isinstance(season_data_df.columns, pd.MultiIndex):
        season_data_df.columns = [col.strip() if not isinstance(grp, str) or "Unnamed" in grp or pd.isna(grp)
                                   else f"{grp.strip()} {col.strip()}" if isinstance(col, str) and not pd.isna(col)
                                   and not "Unnamed" in col
                                   else grp.strip() for grp, col in season_data_df.columns]
    else:
        season_data_df.columns = [col.strip() for col in season_data_df.columns]

    # print(f"here are the season dta column names {season_data_df.columns}")

    # Rename column names to be consistent with the player table
    season_data_df = season_data_df.rename(columns={
        "Position Estimate PG%": "PG%",
        "Position Estimate SG%": "SG%",
        "Position Estimate SF%": "SF%",
        "Position Estimate PF%": "PF%",
        "Position Estimate C%": "C%",
        "+/- Per 100 Poss OnCourt": "+/- Per 100 Possessions (On court)",
        "+/- Per 100 Poss On-Off": "+/- Net Per 100 Possessions",
        "Turnovers BadPass": "Bad Pass Turnovers",
        "Turnovers LostBall": "Lost Ball Turnovers",
        "Fouls Committed Shoot": "Shooting Fouls Committed",
        "Fouls Committed Off.": "Offensive Fouls Committed",
        "Fouls Drawn Shoot": "Shooting Fouls Drawn",
        "Fouls Drawn Off.": "Offensive Fouls Drawn",
        "Misc. PGA": "Points Generated on Assists",
        "Misc. And1": "And1's",
        "Misc. Blkd": "FG's Blocked"
    })
    # print(f"here are the season dta column names after renaming {season_data_df.columns}")

    # Now that you have the season data, filter it, so it only contains players that played over 1000 minutes
    season_data_df["MP"] = pd.to_numeric(season_data_df["MP"], errors="coerce")  # Make sure MP is numeric
    season_data_df = season_data_df[season_data_df["MP"] >= 1000]  # only include players that have played 1000+ mins

    season_data_df['G'] = pd.to_numeric(season_data_df['G'], errors="coerce")

    # get the average for each stat in the Per Game table
    cols_to_keep = [
        "+/- Per 100 Possessions (On court)",
        "+/- Net Per 100 Possessions",
        "Bad Pass Turnovers",
        "Lost Ball Turnovers",
        "Shooting Fouls Committed",
        "Offensive Fouls Committed",
        "Shooting Fouls Drawn",
        "Offensive Fouls Drawn",
        "And1's",
        "FG's Blocked"
    ]

    season_data_df = season_data_df[cols_to_keep]

    # get the average for each stat in the Per Game table
    age_22_df = age_22_df[cols_to_keep]

    # convert columns to numeric values
    season_data_df["+/- Per 100 Possessions (On court)"] = pd.to_numeric(season_data_df["+/- Per 100 Possessions "
                                                                                        "(On court)"], errors='coerce')
    season_data_df["+/- Net Per 100 Possessions"] = pd.to_numeric(season_data_df["+/- Net Per 100 Possessions"],
                                                                  errors='coerce')
    season_data_df["Bad Pass Turnovers"] = pd.to_numeric(season_data_df["Bad Pass Turnovers"], errors='coerce')
    season_data_df["Lost Ball Turnovers"] = pd.to_numeric(season_data_df["Lost Ball Turnovers"], errors='coerce')
    season_data_df["Shooting Fouls Committed"] = pd.to_numeric(season_data_df["Shooting Fouls Committed"],
                                                               errors='coerce')
    season_data_df["Offensive Fouls Committed"] = pd.to_numeric(season_data_df["Offensive Fouls Committed"],
                                                                errors='coerce')
    season_data_df["Shooting Fouls Drawn"] = pd.to_numeric(season_data_df["Shooting Fouls Drawn"], errors='coerce')
    season_data_df["Offensive Fouls Drawn"] = pd.to_numeric(season_data_df["Offensive Fouls Drawn"], errors='coerce')
    season_data_df["And1's"] = pd.to_numeric(season_data_df["And1's"], errors='coerce')
    season_data_df["FG's Blocked"] = pd.to_numeric(season_data_df["FG's Blocked"], errors='coerce')

    onCourt_avg = season_data_df["+/- Per 100 Possessions (On court)"].mean()
    on_off_avg = season_data_df["+/- Net Per 100 Possessions"].mean()
    bad_pass_turn_avg = season_data_df["Bad Pass Turnovers"].mean()
    lost_ball_turn_avg = season_data_df["Lost Ball Turnovers"].mean()
    shooting_fc_avg = season_data_df["Shooting Fouls Committed"].mean()
    off_fc_avg = season_data_df["Offensive Fouls Committed"].mean()
    shooting_fd_avg = season_data_df["Shooting Fouls Drawn"].mean()
    off_fd_avg = season_data_df["Offensive Fouls Drawn"].mean()
    and1s_avg = season_data_df["And1's"].mean()
    times_blocked_avg = season_data_df["FG's Blocked"].mean()
    '''la_three_avg = df_pbp["FT"].mean()
    la_efg_avg = df_pbp["FTA"].mean()
    la_ft_avg = df_pbp["FT%"].mean()
    la_ts_avg = df_pbp["ORB"].mean()
    la_ftr_avg = df_pbp["DRB"].mean()
    la_3par_avg = df_pbp["TRB"].mean()
    added_fg_avg = df_pbp["AST"].mean()
    added_ts_avg = df_pbp["STL"].mean()
    '''
    '''# plot player vs league average stats in year 22 season
    1. Add columns to compare
    2. Convert all values in age22df to numerical values
    3. Get the player's row of stats
    4. Place league average values into a list
    5. Plot the data 
    '''

    age_22_df[cols_to_keep] = age_22_df[cols_to_keep].apply(pd.to_numeric, errors='coerce')
    # age_22_df.dropna(subset=cols_to_keep, inplace=True)

    player_stats = age_22_df[cols_to_keep].iloc[0]  # using iloc here turn it from a dataframe to a series

    league_avg_list = [
        onCourt_avg, on_off_avg, bad_pass_turn_avg, lost_ball_turn_avg, shooting_fc_avg, off_fc_avg, shooting_fd_avg,
        off_fd_avg, and1s_avg, times_blocked_avg
    ]

    # plot the data
    x = np.arange(len(cols_to_keep))
    width = 0.35

    fig, ax = plt.subplots(figsize=(20, 8))
    bars1 = ax.bar(x - width / 2, player_stats, width, label=mvp_player)
    bars2 = ax.bar(x + width / 2, league_avg_list, width, label='League Avg')

    ax.set_ylabel('Stat Value')
    ax.set_title(f'{mvp_player} vs League Average Play by Play (Age 22 Season)')
    ax.set_xticks(x)
    ax.set_xticklabels(cols_to_keep, rotation=45, ha='right')
    ax.legend()

    for bar in bars1 + bars2:
        height = bar.get_height()
        ax.annotate(f"{height:.2f}",
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 8),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=7)

    plt.tight_layout()
    plt.show()


def compare_thresholds(threshold_response):
    """
    Method Pseudocode
    1. Get age 22 season data for player ✅
    2. Get MP ✅
    3. Get USG% ✅
    4. Get AST% and TOV% ✅
    5. Get A/T% ✅
    6. Get PER ✅
    7. Plot data against MVP Predictor Thresholds
    """
    if threshold_response.status_code == 200:
        soup = BeautifulSoup(threshold_response.content, 'html.parser')
        table = soup.find(name='table', id='advanced')

        if table:
            tables = pd.read_html(url)

            df = tables[7]
            df['Age'] = pd.to_numeric(df['Age'], errors='coerce')
            age_22_df = df[df['Age'] == 22].copy()

            minutes_played = age_22_df['MP'].values[0]
            usage_percentage = age_22_df['USG%'].values[0]
            assist_percentage = age_22_df['AST%'].values[0]
            tov_percentage = age_22_df['TOV%'].values[0]
            at_ratio = assist_percentage/tov_percentage
            per = age_22_df['PER'].values[0]

            min_flag = True if minutes_played >= 650 else False
            player_stats = [min_flag, usage_percentage, assist_percentage, at_ratio, per]
            threshold_list = [0, 24, 12, 1.5, 20]
            xbar_names = ['Minutes', 'Usage %', 'Assist %', 'Assist/Turnover ratio', 'PER']

            # try to plot the data yourself
            x = np.arange(len(player_stats))
            width = 0.35

            fig, ax = plt.subplots(figsize=(20, 8))
            bars1 = ax.bar(x - width / 2, player_stats, width, label=mvp_player)
            bars2 = ax.bar(x + width / 2, threshold_list, width, label="MVP Prospect Thresholds")

            ax.set_ylabel('Stat Value')
            ax.set_title(f"{mvp_player}'s MVP Prospect Profile")
            ax.set_xticks(x)
            ax.set_xticklabels(xbar_names, rotation=45, ha='right')
            ax.legend()

            for bar in bars1 + bars2:  # concatenates bars1 and bars2 into a list to iterate from
                height = bar.get_height()  # gets the height of the bar
                ax.annotate(f"{height: 0.2f}",  # displays the height
                            xy=(bar.get_x() + bar.get_width() / 2, height),  # where to position the data
                            xytext=(0, 3),  # position the data higher than the bar
                            textcoords='offset points',  # tells matplotlib to interpret xytext as points not data
                            ha="center", va='bottom', fontsize=8)

            plt.tight_layout
            plt.show()


def print_menu():
    option = input("\nSelect your option: \n\n"
                   "1. Compare Per 36 Stats\n"
                   "2. Compare Per 100 Possessions Stats\n"
                   "3. Compare Advanced Stats\n"
                   "4. Compare Adjusted Shooting Stats\n"
                   "5. Compare Play-by-play Stats\n"
                   "6. Compare Shooting Stats\n"
                   "7. Compare Against John's Thresholds\n"
                   "8. Quit\n")
    return int(option)


option = print_menu()


def menu_switch(menu_option):
    menu_option = int(menu_option)

    match menu_option:
        case 1:  # Compare per 26 stats ✅
            compare_per36(response)

        case 2:  # Compare per 100 possessions stats ✅
            compare_per_100_poss()

        case 3:  # Compare advanced stats ✅
            compare_advanced(response)

        case 4:  # Compare adjusted shooting stats
            compare_adj_shooting()

        case 5:  # Compare play-by-play stats ✅
            compare_pbp()

        case 6:  # Compare shooting stats
            compare_shooting(response)

        case 7:  # Compare against John's thresholds ✅
            compare_thresholds(response)

        case 8:  # ✅
            print("Have a great day!")


menu_switch(option)
