# asgmt-6-programming-and-data-analysis-2026

> Assignment 6: Programming and Data Analysis 2026.

- Define functions in `answers.py` given their names, templates, and docstrings.
- Run `test-runner.py` to validate your functions.
- Upload `answers.py` to [NTU COOL](https://cool.ntu.edu.tw).
- Do not use `input()` functions in `answers.py`, it breaks batch grading.
- Do not include `test-runner.py` in `answers.py`, only submit functions/classes defined by you.

## 01. Define a function `find_teams_conference_division()` which returns a team's conference and division in a `tuple` given team's abbreviation, based on `teams_nba.json` in working directory.

```python
def find_teams_conference_division(team_abb: str) -> tuple:
    """
    >>> find_teams_conference_division("BOS")
    ('East', 'Atlantic')
    >>> find_teams_conference_division("MIA")
    ('East', 'Southeast')
    >>> find_teams_conference_division("LAL")
    ('West', 'Pacific')
    >>> find_teams_conference_division("DEN")
    ('West', 'Northwest')
    """
    ### BEGIN SOLUTION
    
    ### END SOLUTION
```

## 02. Define a function `find_teams_city()` which returns a team's city given team's name, based on `teams_nba.json` in working directory.

```python
def find_teams_city(team_name: str) -> str:
    """
    >>> find_teams_city("Celtics")
    'Boston'
    >>> find_teams_city("Heat")
    'Miami'
    >>> find_teams_city("Lakers")
    'Los Angeles'
    >>> find_teams_city("Nuggets")
    'Denver'
    """
    ### BEGIN SOLUTION
    
    ### END SOLUTION
```

## 03. Define a function `map_teams_name_abb()` which return a team's abbreviation given team's full name, vice versa based on `teams_nba.json` in working directory.

```python
def map_teams_name_abb(team_full_name_abb: str) -> str:
    """
    >>> map_teams_name_abb("ATL")
    'Atlanta Hawks'
    >>> map_teams_name_abb("Atlanta Hawks")
    'ATL'
    >>> map_teams_name_abb("BOS")
    'Boston Celtics'
    >>> map_teams_name_abb("Boston Celtics")
    'BOS'
    """
    ### BEGIN SOLUTION
    
    ### END SOLUTION
```

## 04. Define a function `find_top_gun_maverick()` which finds out "Top Gun: Maverick" given `movies.csv` in working directory.

```python
def find_top_gun_maverick() -> pd.core.frame.DataFrame:
    """
    >>> top_gun_maverick = find_top_gun_maverick()
    >>> type(top_gun_maverick)
    pandas.core.frame.DataFrame
    >>> top_gun_maverick.shape
    (1, 5)
    >>> print(top_gun_maverick)
          id              title  release_year  runtime  rating
    126  127  Top Gun: Maverick          2022      130     8.3
    """
    ### BEGIN SOLUTION
    
    ### END SOLUTION
```

## 05. Define a function `find_starwars_episodes()` which finds out "Star Wars" episodes given `movies.csv` in working directory.

```python
def find_starwars_episodes() -> pd.core.frame.DataFrame:
    """
    >>> starwars_episodes = find_starwars_episodes()
    >>> type(starwars_episodes)
    pandas.core.frame.DataFrame
    >>> starwars_episodes.shape
    (3, 5)
    >>> print(starwars_episodes)
        id                                           title  release_year  runtime  rating
    15  16  Star Wars: Episode V - The Empire Strikes Back          1980      124     8.7
    29  30              Star Wars: Episode IV - A New Hope          1977      121     8.6
    91  92      Star Wars: Episode VI - Return of the Jedi          1983      131     8.3
    """
    ### BEGIN SOLUTION
    
    ### END SOLUTION
```

## 06. Define a function `find_batman_episodes()` which finds out "Batman" episodes given `movies.csv` in working directory.

```python
def find_batman_episodes() -> pd.core.frame.DataFrame:
    """
    >>> batman_episodes = find_batman_episodes()
    >>> type(batman_episodes)
    pandas.core.frame.DataFrame
    >>> batman_episodes.shape
    (3, 5)
    >>> print(batman_episodes)
          id                  title  release_year  runtime  rating
    2      3        The Dark Knight          2008      152     9.0
    69    70  The Dark Knight Rises          2012      164     8.4
    128  129          Batman Begins          2005      140     8.2
    """
    ### BEGIN SOLUTION
    
    ### END SOLUTION
```

## 07. Define a function `get_roster()` which returns player or coach names as a `list` given `team_taiwan.csv` in working directory.

```python
def get_roster(roster_type: str) -> list:
    """
    >>> roster_players = get_roster("players")
    >>> type(roster_players)
    list
    >>> len(roster_players)
    28
    >>> "CHEN Chieh-Hsien" in roster_players
    True
    >>> roster_coaches = get_roster("coaches")
    >>> type(roster_coaches)
    list
    >>> len(roster_coaches)
    8
    >>> "PENG Cheng-Min" in roster_coaches
    True
    >>> roster_pitchers = get_roster("pitchers")
    >>> type(roster_pitchers)
    list
    >>> len(roster_pitchers)
    13
    >>> "LIN Yu-Min" in roster_pitchers
    True
    """
    ### BEGIN SOLUTION

    ### END SOLUTION
```

## 08. Define a function `get_n_sheets()` which returns number of sheets given a Excel workbook e.g. `councilors_taipei_2026.xls` in working directory.

```python
def get_n_sheets(workbook_file_path: str) -> int:
    """
    >>> n_sheets = get_n_sheets("councilors_taipei_2026.xls")
    >>> print(n_sheets)
    8
    """
    ### BEGIN SOLUTION
    
    ### END SOLUTION
```

## 09. Define a function `get_n_candidates()` which returns number of candidates given `councilors_taipei_2026.xls` in working directory.

```python
def get_n_candidates() -> pd.core.frame.DataFrame:
    """
    >>> n_candidates = get_n_candidates()
    >>> print(n_candidates)
      polling_district district  n_candidates
    0            第1選舉區     士林北投            20
    1            第2選舉區     內湖南港            13
    2            第3選舉區     松山信義            13
    3            第4選舉區     中山大同            14
    4            第5選舉區     中正萬華            14
    5            第6選舉區     大安文山            18
    6            第7選舉區    平地原住民             2
    7            第8選舉區    山地原住民             3
    """
    ### BEGIN SOLUTION
    
    ### END SOLUTION
```

## 10. Define a function `get_candidate_votes()` which returns votes for each candidate given `councilors_taipei_2026.xls` in working directory.

```python
def get_candidate_votes() -> pd.core.frame.DataFrame:
    """
    >>> candidate_votes = get_candidate_votes()
    >>> print(candidate_votes)
        polling_district district  number                 name  party  votes
    0             第1選舉區     士林北投       1                  汪志冰  中國國民黨  16217
    1             第1選舉區     士林北投       2                  林杏兒  中國國民黨  13571
    2             第1選舉區     士林北投       3                  陳怡潔      無  14575
    3             第1選舉區     士林北投       4                  陳慈慧  民主進步黨  25023
    4             第1選舉區     士林北投       5                  林世宗  民主進步黨  18140
    ..              ...      ...     ...                  ...    ...    ...
    92            第7選舉區    平地原住民       1    林筱薇 Icyang Tamana      無   1563
    93            第7選舉區    平地原住民       2                  李芳儒  中國國民黨   3382
    94            第8選舉區    山地原住民       1  孔垂崢 Haisul Islituan      無    759
    95            第8選舉區    山地原住民       2                  林家豪  民主進步黨    913
    96            第8選舉區    山地原住民       3                 李傅鈺婷  中國國民黨   2083

    [97 rows x 6 columns]
    """
    ### BEGIN SOLUTION
    
    ### END SOLUTION
```