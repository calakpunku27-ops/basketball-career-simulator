import random

# ─────────────────────────────────────────
# PLAYER
# ─────────────────────────────────────────
class Player:
    def __init__(self, name, position):
        self.name = name
        self.position = position
        self.age = 21
        self.jersey_number = 11
        self.team = None
        self.speed = random.randint(75, 80)
        self.shooting = random.randint(85, 90)
        self.ball_handling = random.randint(65, 70)
        self.passing = random.randint(80, 85)
        self.defense = random.randint(95, 99)
        self.rebounding = random.randint(70, 75)
        self.basketball_iq = random.randint(80, 85)
        self.strength = random.randint(73, 80)
        self.mid_range = random.randint(75, 80)
        self.three_point = random.randint(80, 85)
        self.vertical = random.randint(60, 65)
        self.stamina = random.randint(85, 88)
        self.dunking = random.randint(75, 80)
        self.ppg = 0
        self.rpg = 0
        self.apg = 0
        self.spg = 0
        self.bpg = 0
        self.season_wins = 0
        self.season_losses = 0
        self.trophies = []

    def display(self):
        print("==========================")
        print(f"  {self.name} | #{self.jersey_number} | {self.position} | Age {self.age}")
        print(f"  Team: {self.team}")
        print("==========================")
        print(f"  Speed:         {self.speed}")
        print(f"  Shooting:      {self.shooting}")
        print(f"  Ball Handling: {self.ball_handling}")
        print(f"  Passing:       {self.passing}")
        print(f"  Defense:       {self.defense}")
        print(f"  Rebounding:    {self.rebounding}")
        print(f"  Basketball IQ: {self.basketball_iq}")
        print(f"  Strength:      {self.strength}")
        print(f"  Mid Range:     {self.mid_range}")
        print(f"  Three Point:   {self.three_point}")
        print(f"  Vertical:      {self.vertical}")
        print(f"  Stamina:       {self.stamina}")
        print(f"  Dunking:       {self.dunking}")
        print("==========================")


# ─────────────────────────────────────────
# TEAMS
# ─────────────────────────────────────────
TEAMS = (
    ("Hawks", "Atlanta"), ("Celtics", "Boston"), ("Nets", "Brooklyn"),
    ("Hornets", "Charlotte"), ("Bulls", "Chicago"), ("Cavaliers", "Cleveland"),
    ("Mavericks", "Dallas"), ("Nuggets", "Denver"), ("Pistons", "Detroit"),
    ("Warriors", "Golden State"), ("Rockets", "Houston"), ("Pacers", "Indiana"),
    ("Clippers", "Los Angeles"), ("Lakers", "Los Angeles"), ("Grizzlies", "Memphis"),
    ("Heat", "Miami"), ("Bucks", "Milwaukee"), ("Timberwolves", "Minnesota"),
    ("Pelicans", "New Orleans"), ("Knicks", "New York"), ("Thunder", "Oklahoma City"),
    ("Magic", "Orlando"), ("76ers", "Philadelphia"), ("Suns", "Phoenix"),
    ("Trail Blazers", "Portland"), ("Kings", "Sacramento"), ("Spurs", "San Antonio"),
    ("Raptors", "Toronto"), ("Jazz", "Utah"), ("Wizards", "Washington"),
    ("Supersonics", "Seattle"), ("Panthers", "Pittsburgh"),
)

EAST = [
    "Atlanta Hawks", "Boston Celtics", "Brooklyn Nets",
    "Charlotte Hornets", "Chicago Bulls", "Cleveland Cavaliers",
    "Detroit Pistons", "Indiana Pacers", "Miami Heat",
    "Milwaukee Bucks", "New York Knicks", "Orlando Magic",
    "Philadelphia 76ers", "Toronto Raptors", "Washington Wizards",
    "Pittsburgh Panthers"
]

WEST = [
    "Dallas Mavericks", "Denver Nuggets", "Golden State Warriors",
    "Houston Rockets", "Los Angeles Clippers", "Los Angeles Lakers",
    "Memphis Grizzlies", "Minnesota Timberwolves", "New Orleans Pelicans",
    "Oklahoma City Thunder", "Phoenix Suns", "Portland Trail Blazers",
    "Sacramento Kings", "San Antonio Spurs", "Utah Jazz",
    "Seattle Supersonics"
]


# ─────────────────────────────────────────
# DRAFT
# ─────────────────────────────────────────
def run_draft(calvin):
    print("\n🏀 Welcome to the NBA Draft!")
    calvin_pick = random.randint(1, 64)
    teams = list(TEAMS)

    for pick in range(1, 65):
        team = teams[(pick - 1) % 32]
        if pick == calvin_pick:
            calvin.team = f"{team[1]} {team[0]}"
            print(f"🎉 The Pick is In! Calvin Akpunku has been drafted to the {calvin.team}!")
        else:
            print(f"Pick {pick}: {team[1]} {team[0]}")


# ─────────────────────────────────────────
# SEASON
# ─────────────────────────────────────────
def simulate_game(calvin):
    points = random.randint(15, calvin.shooting // 2)
    rebounds = random.randint(1, calvin.rebounding // 8)
    assists = random.randint(1, calvin.passing // 9)
    steals = random.randint(0, calvin.defense // 17)
    blocks = random.randint(0, calvin.defense // 25)
    turnovers = random.randint(0, (100 - calvin.ball_handling) // 10)
    minutes = random.randint(20, calvin.stamina // 2)
    fouls = random.randint(0, 6)
    fg_attempts = random.randint(8, 20)
    fg_made = random.randint(3, fg_attempts)
    three_attempts = random.randint(2, 8)
    three_made = random.randint(0, three_attempts)
    ft_attempts = random.randint(0, calvin.shooting // 10)
    ft_made = random.randint(0, ft_attempts)
    performance = points + rebounds + assists - turnovers
    if performance > 25:
        plus_minus = random.randint(5, 15)
    elif performance > 15:
        plus_minus = random.randint(-5, 10)
    else:
        plus_minus = random.randint(-15, 0)
    result = random.choice(["W", "W", "W", "L", "L"])
    return result, points, rebounds, assists, steals, blocks, turnovers, minutes, fouls, plus_minus, fg_made, fg_attempts, three_made, three_attempts, ft_made, ft_attempts


def run_season(calvin):
    print("\n🏀 SIMULATING 82 GAME SEASON...")
    wins = losses = 0
    total_points = total_rebounds = total_assists = 0
    total_steals = total_blocks = total_turnovers = 0
    total_minutes = total_fouls = total_plus_minus = 0
    total_fg_made = total_fg_attempts = 0
    total_three_made = total_three_attempts = 0
    total_ft_made = total_ft_attempts = 0

    for game in range(1, 83):
        result, points, rebounds, assists, steals, blocks, turnovers, minutes, fouls, plus_minus, fg_made, fg_attempts, three_made, three_attempts, ft_made, ft_attempts = simulate_game(calvin)
        if result == "W":
            wins += 1
        else:
            losses += 1
        total_points += points
        total_rebounds += rebounds
        total_assists += assists
        total_steals += steals
        total_blocks += blocks
        total_turnovers += turnovers
        total_minutes += minutes
        total_fouls += fouls
        total_plus_minus += plus_minus
        total_fg_made += fg_made
        total_fg_attempts += fg_attempts
        total_three_made += three_made
        total_three_attempts += three_attempts
        total_ft_made += ft_made
        total_ft_attempts += ft_attempts

    calvin.ppg = round(total_points / 82, 1)
    calvin.rpg = round(total_rebounds / 82, 1)
    calvin.apg = round(total_assists / 82, 1)
    calvin.spg = round(total_steals / 82, 1)
    calvin.bpg = round(total_blocks / 82, 1)
    calvin.season_wins = wins
    calvin.season_losses = losses

    print("\n==========================")
    print("  SEASON COMPLETE")
    print("==========================")
    print(f"  Record:  {wins}W - {losses}L")
    print(f"  PPG:     {calvin.ppg}")
    print(f"  RPG:     {calvin.rpg}")
    print(f"  APG:     {calvin.apg}")
    print(f"  SPG:     {calvin.spg}")
    print(f"  BPG:     {calvin.bpg}")
    print(f"  TPG:     {round(total_turnovers / 82, 1)}")
    print(f"  MPG:     {round(total_minutes / 82, 1)}")
    print(f"  FG%:     {round(total_fg_made / total_fg_attempts * 100, 1)}%")
    print(f"  3PT%:    {round(total_three_made / total_three_attempts * 100, 1)}%")
    print(f"  FT%:     {round(total_ft_made / total_ft_attempts * 100, 1) if total_ft_attempts > 0 else 0.0}%")
    print(f"  +/-:     {total_plus_minus}")
    print("==========================")


# ─────────────────────────────────────────
# PLAYOFFS
# ─────────────────────────────────────────
def check_playoffs(calvin):
    if calvin.season_wins >= 50:
        print("✅ Calvin made the playoffs!")
    elif calvin.season_wins >= 45:
        print("Calvin sneaked into the playoffs!")
    elif calvin.season_wins >= 40:
        print("Calvin is in play-in contention!")
    else:
        print("Calvin missed the playoffs.")


def play_series(calvin, opponent):
    calvin_wins = 0
    opponent_wins = 0
    game_num = 0

    while calvin_wins < 4 and opponent_wins < 4:
        game_num += 1
        result, points, rebounds, assists, *_ = simulate_game(calvin)
        if result == "W":
            calvin_wins += 1
        else:
            opponent_wins += 1
        print(f"  Game {game_num}: {result}  | {points} PTS  {rebounds} REB  {assists} AST  |  Series: {calvin_wins}-{opponent_wins}")

    if calvin_wins == 4:
        print(f"✅ Calvin wins the series against {opponent}!")
        return "W"
    else:
        print(f"❌ Calvin loses the series against {opponent}!")
        return "L"


def run_playoffs(calvin):
    print("\n🏀 NBA PLAYOFFS BEGIN!")
    calvin_conference = random.choice(["East", "West"])
    conference_opponents = random.sample(EAST if calvin_conference == "East" else WEST, 3)
    finals_opponent = random.choice(WEST if calvin_conference == "East" else EAST)
    opponents = conference_opponents + [finals_opponent]
    rounds = ["First Round", "Semifinals", "Conference Finals", "NBA Finals"]

    for i, round_name in enumerate(rounds):
        print(f"\n🏀 {round_name.upper()} — vs {opponents[i]}")
        result = play_series(calvin, opponents[i])
        if result == "L":
            print(f"\n💔 Calvin's playoff run ends in the {round_name}.")
            return "L"

    print("\n🏆 CALVIN AKPUNKU IS AN NBA CHAMPION! 🏆")
    calvin.trophies.append("NBA Championship")
    return "W"


# ─────────────────────────────────────────
# AWARDS
# ─────────────────────────────────────────
def run_awards(calvin, season=1, championships=0, prev_ppg=0):
    print("\n==========================")
    print("       AWARDS CEREMONY")
    print("==========================")

    if calvin.ppg >= 30:
        print(f"👑 Calvin wins the Scoring Title at {calvin.ppg} PPG!")
    if calvin.ppg >= 28 and calvin.apg >= 6:
        print("🏆 Calvin Akpunku is the Kia NBA MVP!")
    if calvin.spg >= 2.5 and calvin.bpg >= 1.5:
        print("🛡️ Calvin is the Defensive Player of the Year!")
    if calvin.ppg >= 18:
        print("⭐ Calvin made the All-Star Game!")
    if calvin.ppg >= 25 and calvin.apg >= 5:
        print("🏅 First Team All-NBA!")
    elif calvin.ppg >= 22:
        print("🏅 Second Team All-NBA!")
    elif calvin.ppg >= 18:
        print("🏅 Third Team All-NBA!")
    if calvin.ppg >= 25 and calvin.spg >= 2.0:
        print("🔥 Clutch Player of the Year!")
    if season == 1 and calvin.ppg >= 20:
        print("🌟 Rookie of the Year!")
    improvement = round(calvin.ppg - prev_ppg, 1)
    if improvement >= 8:
        print(f"📈 Most Improved Player! (+{improvement} PPG)")
    if season >= 15 and championships >= 1:
        print("🐐 Calvin Akpunku inducted into the Hall of Fame!")
    print("==========================")


# ─────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────
def main():
    print("==========================")
    print("  🏀 NBA CAREER MODE")
    print("  Calvin Akpunku | SG | #11")
    print("==========================")

    calvin = Player("Calvin Akpunku", "SG")
    calvin.display()
    run_draft(calvin)

    season = 1
    championships = 0
    prev_ppg = 0

    while True:
        print(f"\n🏀 SEASON {season} BEGINS")
        run_season(calvin)
        check_playoffs(calvin)

        if calvin.season_wins >= 40:
            result = run_playoffs(calvin)
            if result == "W":
                championships += 1
                print(f"🏆 Calvin now has {championships} championship(s)!")

        run_awards(calvin, season, championships, prev_ppg)

        season += 1
        prev_ppg = calvin.ppg
        calvin.age += 1
        print(f"\n📅 Calvin is now {calvin.age} years old")

        again = input("\nPlay next season? (y/n): ")
        if again.lower() != "y":
            print("\n==========================")
            print("  CAREER SUMMARY")
            print("==========================")
            print(f"  Seasons:       {season - 1}")
            print(f"  Championships: {championships}")
            print(f"  Final PPG:     {calvin.ppg}")
            print(f"  Final Age:     {calvin.age}")
            print("==========================")
            print("  Thanks for playing! 🏀")
            print("==========================")
            break


main()
