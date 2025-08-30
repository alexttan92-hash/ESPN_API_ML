import requests

def test_espn_api():
    print("Testing ESPN API endpoints...\n")
    
    # Scoreboard endpoint
    scoreboard_url = "https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard?year=2023&week=1&seasontype=2"
    resp = requests.get(scoreboard_url)
    print("1. Scoreboard endpoint")
    print(f"   URL: {scoreboard_url}")
    print(f"   Status code: {resp.status_code}")
    
    if resp.status_code == 200:
        data = resp.json()
        events = data.get("events", [])
        print(f"   Found {len(events)} games")
        
        if events:
            first_game = events[0]
            comp = first_game["competitions"][0]
            home = [c for c in comp["competitors"] if c["homeAway"] == "home"][0]
            away = [c for c in comp["competitors"] if c["homeAway"] == "away"][0]
            
            print(f"   Sample game: {away['team']['displayName']} @ {home['team']['displayName']}")
            print(f"   Score: {away.get('score', 'N/A')} - {home.get('score', 'N/A')}")
            
            # Summary test
            game_id = first_game["id"]
            summary_url = f"https://site.api.espn.com/apis/site/v2/sports/football/nfl/summary?event={game_id}"
            resp2 = requests.get(summary_url)
            print("\n2. Summary endpoint")
            print(f"   URL: {summary_url}")
            print(f"   Status code: {resp2.status_code}")
            
            if resp2.status_code == 200:
                summary_data = resp2.json()
                boxscore = summary_data.get("boxscore", {})
                players = boxscore.get("players", [])
                print(f"   Found {len(players)} teams with player data")
                if players:
                    categories = [cat.get("name") for cat in players[0].get("statistics", [])]
                    print(f"   Available stat categories: {categories}")
    print("\nAPI test completed!")

if __name__ == "__main__":
    test_espn_api()
