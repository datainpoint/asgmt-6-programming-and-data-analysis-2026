import unittest
import importlib
import numpy as np
import pandas as pd

class TestAssignmentSix(unittest.TestCase):
    def test_01(self):
        self.assertEqual(asgmt.find_teams_conference_division("BOS"), ('East', 'Atlantic'))
        self.assertEqual(asgmt.find_teams_conference_division("MIA"), ('East', 'Southeast'))
        self.assertEqual(asgmt.find_teams_conference_division("NYK"), ('East', 'Atlantic'))
        self.assertEqual(asgmt.find_teams_conference_division("PHI"), ('East', 'Atlantic'))
        self.assertEqual(asgmt.find_teams_conference_division("LAL"), ('West', 'Pacific'))
        self.assertEqual(asgmt.find_teams_conference_division("DEN"), ('West', 'Northwest'))
        self.assertEqual(asgmt.find_teams_conference_division("PHX"), ('West', 'Pacific'))
        self.assertEqual(asgmt.find_teams_conference_division("GSW"), ('West', 'Pacific'))
    def test_02(self):
        self.assertEqual(asgmt.find_teams_city("Celtics"), "Boston")
        self.assertEqual(asgmt.find_teams_city("Heat"), "Miami")
        self.assertEqual(asgmt.find_teams_city("Knicks"), "New York")
        self.assertEqual(asgmt.find_teams_city("76ers"), "Philadelphia")
        self.assertEqual(asgmt.find_teams_city("Lakers"), "Los Angeles")
        self.assertEqual(asgmt.find_teams_city("Nuggets"), "Denver")
        self.assertEqual(asgmt.find_teams_city("Suns"), "Phoenix")
        self.assertEqual(asgmt.find_teams_city("Warriors"), "Golden State")
    def test_03(self):
        self.assertEqual(asgmt.map_teams_name_abb("ATL"), 'Atlanta Hawks')
        self.assertEqual(asgmt.map_teams_name_abb("Atlanta Hawks"), 'ATL')
        self.assertEqual(asgmt.map_teams_name_abb("BOS"), 'Boston Celtics')
        self.assertEqual(asgmt.map_teams_name_abb("Boston Celtics"), 'BOS')
        self.assertEqual(asgmt.map_teams_name_abb("BKN"), 'Brooklyn Nets')
        self.assertEqual(asgmt.map_teams_name_abb("Brooklyn Nets"), 'BKN')
    def test_04(self):
        top_gun_maverick = asgmt.find_top_gun_maverick()
        self.assertIsInstance(top_gun_maverick, pd.core.frame.DataFrame)
        self.assertEqual(top_gun_maverick.shape, (1, 5))
    def test_05(self):
        starwars_episodes = asgmt.find_starwars_episodes()
        self.assertIsInstance(starwars_episodes, pd.core.frame.DataFrame)
        self.assertEqual(starwars_episodes.shape, (3, 5))
    def test_06(self):
        starwars_episodes = asgmt.find_starwars_episodes()
        self.assertIsInstance(starwars_episodes, pd.core.frame.DataFrame)
        self.assertEqual(starwars_episodes.shape, (3, 5))
    def test_07(self):
        roster_players = asgmt.get_roster("players")
        self.assertEqual(len(roster_players), 28)
        self.assertIn("CHEN Chieh-Hsien", roster_players)
        self.assertIn("CHIANG Kun-Yu", roster_players)
        self.assertIn("CHANG Yi", roster_players)
        roster_coaches = asgmt.get_roster("coaches")
        self.assertEqual(len(roster_coaches), 8)
        self.assertIn("PENG Cheng-Min", roster_coaches)
        self.assertIn("TSENG Hao-Jiu", roster_coaches)
        self.assertIn("WANG Chien-Ming", roster_coaches)
        roster_pitchers = asgmt.get_roster("pitchers")
        self.assertEqual(len(roster_pitchers), 13)
        self.assertIn("LIN Yu-Min", roster_pitchers)
        self.assertIn("CHANG Yi", roster_pitchers)
    def test_08(self):
        n_sheets = asgmt.get_n_sheets("councilors_taipei_2026.xls")
        self.assertEqual(n_sheets, 8)
    def test_09(self):
        n_candidates = asgmt.get_n_candidates()
        self.assertEqual(n_candidates.shape, (8, 3))
        polling_districts = n_candidates.iloc[:, 0].tolist()
        self.assertIn("第1選舉區", polling_districts)
        self.assertIn("第8選舉區", polling_districts)
        districts = n_candidates.iloc[:, 1].tolist()
        self.assertIn("士林北投", districts)
        self.assertIn("山地原住民", districts)
    def test_10(self):
        candidate_votes = asgmt.get_candidate_votes()
        self.assertGreater(candidate_votes.shape[0], 90)
        self.assertLess(candidate_votes.shape[0], 100)
        self.assertEqual(candidate_votes.shape[1], 6)
        polling_districts = candidate_votes.iloc[:, 0].unique().tolist()
        self.assertIn("第1選舉區", polling_districts)
        self.assertIn("第8選舉區", polling_districts)
        districts = candidate_votes.iloc[:, 1].unique().tolist()
        self.assertIn("士林北投", districts)
        self.assertIn("山地原住民", districts)
        parties = candidate_votes.iloc[:, 4].unique().tolist()
        self.assertIn("民主進步黨", parties)
        self.assertIn("無", parties)

asgmt = importlib.import_module("answers")
suite = unittest.TestLoader().loadTestsFromTestCase(TestAssignmentSix)
runner = unittest.TextTestRunner(verbosity=2)
test_results = runner.run(suite)
number_of_failures = len(test_results.failures)
number_of_errors = len(test_results.errors)
number_of_test_runs = test_results.testsRun
number_of_successes = number_of_test_runs - (number_of_failures + number_of_errors)
print("You've got {} successes among {} questions.".format(number_of_successes, number_of_test_runs))