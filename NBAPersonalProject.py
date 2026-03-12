import csv

class Player:
    def __init__(self, name, career_time, ppg, apg, rpg, bpg, spg, pts, rbd, ast, blk, stl, fgpercentage, tspercentage, threepercentage, mvpamount, finalsmvpamount, finalsappearances, bpm, fstteam, sndteam, thrdteam, deffstteam, defsndteam):
        self.name = name
        self.career_time = career_time
        self.ppg = ppg
        self.apg = apg
        self.rpg = rpg
        self.bpg = bpg
        self.spg = spg
        self.bpm = bpm
        self.pts = pts
        self.ast = ast
        self.rbd = rbd
        self.blk = blk
        self.stl = stl
        self.mvpamount = mvpamount
        self.finalsmvpamount = finalsmvpamount
        self.finalsappearances = finalsappearances
        self.fgpercentage = fgpercentage
        self.tspercentage = tspercentage
        self.threepercentage = threepercentage
        self.fstteam = fstteam
        self.sndteam = sndteam
        self.thrdteam = thrdteam
        self.deffstteam = deffstteam
        self.defsndteam = defsndteam

        self.valid_attributes = set()
        for attr, value in self.__dict__.items():
            if attr != 'name' and value is not None:
                self.valid_attributes.add(attr)

    def total_allnba_off_score(self):
        if None in [self.fstteam, self.sndteam, self.thrdteam]:
            return None
        return (3 * self.fstteam) + (2 * self.sndteam) + self.thrdteam

    def total_allnba_def_score(self): 
        if None in [self.deffstteam, self.defsndteam]:
            return None
        return (2 * self.deffstteam) + self.defsndteam

    def player_score(self, weights):
        score = 0
        attributes = {
            "career_time": self.career_time,
            "ppg": self.ppg,
            "apg": self.apg,
            "rpg": self.rpg,
            "bpg": self.bpg,
            "spg": self.spg,
            "bpm": self.bpm,
            "pts": self.pts,
            "ast": self.ast,
            "rbd": self.rbd,
            "blk": self.blk,
            "stl": self.stl,
            "mvpamount": self.mvpamount,
            "finalsmvpamount": self.finalsmvpamount,
            "finalsappearances": self.finalsappearances,
            "fgpercentage": self.fgpercentage,
            "tspercentage": self.tspercentage,
            "threepercentage": self.threepercentage,
            "allnba_off_score": self.total_allnba_off_score(),
            "allnba_def_score": self.total_allnba_def_score()
        }
        
        allnba_off = self.total_allnba_off_score()
        if allnba_off is not None:
            attributes["allnba_off_score"] = allnba_off
            
        allnba_def = self.total_allnba_def_score()
        if allnba_def is not None:
            attributes["allnba_def_score"] = allnba_def
        
        for attr in attributes:
            if attr in weights and attributes[attr] is not None:
                score += attributes[attr] * weights[attr]
        
        return score
    
    def compare_with(self, other, weights):
        common_attributes = self.valid_attributes.intersection(other.valid_attributes)
        
        self_score = self.player_score(weights)
        other_score = other.player_score(weights)
        
        print(f"Comparing using {len(common_attributes)} common attributes:")
        print(", ".join(sorted(common_attributes)))
        
        return self_score, other_score, self_score > other_score

    def __gt__(self, other):
        weights = {
            "career_time": 1.0,
            "ppg": 1.5,
            "apg": 1.2,
            "rpg": 1.2,
            "bpg": 1.3,
            "spg": 1.3,
            "bpm": 5.0,
            "pts": 1.0,
            "ast": 1.0,
            "rbd": 1.0,
            "blk": 1.0,
            "stl": 1.0,
            "mvpamount": 5.0,
            "finalsmvpamount": 6.0,
            "finalsappearances": 3.0,
            "fgpercentage": 2.0,
            "tspercentage": 2.5,
            "threepercentage": 2.2,
            "allnba_off_score": 4.0,
            "allnba_def_score": 3.5
        }

        self_score, other_score, is_greater = self.compare_with(other, weights)
        return is_greater

    def __str__(self):
        result = f""" 
{self.name}'s Career Stats
------------------------------"""
        
        attributes = [
            ("Points Per Game", self.ppg),
            ("Rebounds Per Game", self.rpg),
            ("Assists Per Game", self.apg),
            ("Blocks Per Game", self.bpg),
            ("Steals Per Game", self.spg),
            ("Career Points", self.pts),
            ("Career Assists", self.ast),
            ("Career Rebounds", self.rbd),
            ("Career Blocks", self.blk),
            ("Career Steals", self.stl),
            ("Career Box Plus/Minus", self.bpm),
            ("Career MVP Awards", self.mvpamount),
            ("Career Finals Appearances", self.finalsappearances),
            ("Career Finals MVP's", self.finalsmvpamount),
            ("Career Field Goal Percentage", self.fgpercentage),
            ("Career True Shooting Percentage", self.tspercentage),
            ("Career 3-Point Percentage", self.threepercentage)
        ]
        
        for label, value in attributes:
            if value is not None:
                result += f"\n{label}: {value}"
            else:
                result += f"\n{label}: N/A"
    
        allnba_off = self.total_allnba_off_score()
        if allnba_off is not None:
            result += f"\nCareer All-NBA Team Score: {allnba_off}"
        else:
            result += "\nCareer All-NBA Team Score: N/A"
            
        allnba_def = self.total_allnba_def_score()
        if allnba_def is not None:
            result += f"\nCareer All-NBA Defensive Team Score: {allnba_def}"
        else:
            result += "\nCareer All-NBA Defensive Team Score: N/A"
            
        return result

class Season:
    def __init__(self, year, leagueppg, possessionspergame, leaguefpg):
        self.year = year
        self.leagueppg = leagueppg
        self.possessionspergame = possessionspergame
        self.leaguefpg = leaguefpg

    def __str__(self):
        return f"""
        {self.year}
        -------------------------------
        League-Wide Points Per Game Scored: {self.leagueppg}
        League-Wide Game Pace: {self.possessionspergame} Possessions Per Game
        League-Wide Fouls Committed: {self.leaguefpg} Fouls Per Game
        """
    
def load_players_from_csv(filename):
    """
    Load player data from a CSV file and return a dictionary of Player objects.
    The dictionary keys are player names (lowercase for case-insensitive lookup).
    """
    players = {}
    try:
        with open(filename, 'r', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                try:
                    name = row['name']
                    
                    career_years = row['career_time'].split('-')
                    if len(career_years) == 2:
                        start_year = int(career_years[0])
                        end_year = int(career_years[1])
                        career_time = end_year - start_year + 1  
                    else:
                        career_time = float(row['career_time'])

                    player = Player(
                        name=name,
                        career_time=career_time,
                        ppg=float(row['ppg']),
                        apg=float(row['apg']),
                        rpg=float(row['rpg']),
                        bpg=float(row['bpg']),
                        spg=float(row['spg']),
                        pts=float(row['pts']),
                        rbd=float(row['rbd']),
                        ast=float(row['ast']),
                        blk=float(row['blk']),
                        stl=float(row['stl']),
                        fgpercentage=float(row['fgpercentage']),
                        tspercentage=float(row['tspercentage']),
                        threepercentage=float(row['threepercentage']),
                        mvpamount=float(row['mvpamount']),
                        finalsmvpamount=float(row['finalsmvpamount']),
                        finalsappearances=float(row['finalsappearances']),
                        fstteam=int(row['fstteam']),
                        sndteam=int(row['sndteam']),
                        thrdteam=int(row['thrdteam']),
                        deffstteam=int(row['deffstteam']),
                        defsndteam=int(row['defsndteam']),
                        bpm=float(row['bpm'])
                    )
                    players[name.lower()] = player
                except (KeyError, ValueError) as e:
                    print(f"Error processing player {row.get('name', 'unknown')}: {e}")
                    continue
                
                    
        print(f"Successfully loaded {len(players)} players from {filename}")
        return players
    except FileNotFoundError:
        print(f"File {filename} not found")
        return {}
    except Exception as e:
        print(f"Error loading data: {e}")
        return {}

def get_player_by_name(players_dict, name):
    name_lower = name.lower().strip()
    
    if name_lower in players_dict:
        return players_dict[name_lower]
    
    return None

def main():
    csv_file = "/Users/johndominianni/Desktop/nbatop100.csv"

    player_database = load_players_from_csv(csv_file)
    
    if not player_database:
        print("No player data available. Please check your CSV file.")
        return
    
    player1_name = input("Enter the name of the first player: ")
    
    player1 = get_player_by_name(player_database, player1_name)
    if not player1: 
        print(f"{player1_name} is not in the database")
        exit()

    player2_name = input("Enter the name of the second player: ")
    
    player2 = get_player_by_name(player_database, player2_name)
    if not player2: 
        print(f"{player2_name} is not in the database")
        exit()

    weights = {
    "career_time": 1.0,
    "ppg": 1.5,
    "apg": 1.2,
    "rpg": 1.2,
    "bpg": 1.3,
    "spg": 1.3,
    "pts": 1.0,
    "ast": 1.0,
    "rbd": 1.0,
    "blk": 1.0,
    "stl": 1.0,
    "mvpamount": 5.0,
    "finalsmvpamount": 6.0,
    "finalsappearances": 3.0,
    "fgpercentage": 2.0,
    "tspercentage": 2.5,
    "threepercentage": 2.2,
    "allnba_off_score": 4.0,
    "allnba_def_score": 3.5,
    "bpm": 5.0
    }

    if player1 > player2:
        print(player1)
        print(player2)
        print(f"{player1.name}'s overall score is {player1.player_score(weights)}")
        print(f"{player2.name}'s overall score is {player2.player_score(weights)}")
        print(f"{player1.name} is better than {player2.name}")
    else:
        print(player1)
        print(player2)
        print(f"{player2.name}'s overall score is {player2.player_score(weights)}")
        print(f"{player1.name}'s overall score is {player1.player_score(weights)}")
        print(f"{player2.name} is better than {player1.name}")

if __name__ == "__main__":
    main()