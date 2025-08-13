import requests

API_KEY = "b82fd8ad-2a6b-4333-8b1b-19a1f65d00cc"

def get_player_id(player_name):
    url = f"https://cricapi.com/api/playerFinder?apikey={API_KEY}&name={player_name}"
    response = requests.get(url)
    data = response.json()
    if data['data']:
        # Take first matching player id
        return data['data'][0]['pid']
    else:
        return None

def get_player_stats(player_id):
    url = f"https://cricapi.com/api/playerStats?apikey={API_KEY}&pid={player_id}"
    response = requests.get(url)
    return response.json()

def main():
    player_name = input("Enter cricketer name: ")
    player_id = get_player_id(player_name)
    if not player_id:
        print("Player not found.")
        return

    stats = get_player_stats(player_id)
    
    # Print some recent stats (Test, ODI, T20I)
    print(f"\nStatistics for {player_name}:\n")
    if 'data' in stats:
        batting = stats['data'].get('batting', {})
        bowling = stats['data'].get('bowling', {})

        print("Batting Stats:")
        for format in ['Tests', 'ODIs', 'T20Is']:
            if format in batting:
                print(f" {format}: {batting[format]}")

        print("\nBowling Stats:")
        for format in ['Tests', 'ODIs', 'T20Is']:
            if format in bowling:
                print(f" {format}: {bowling[format]}")
    else:
        print("No stats available.")

if __name__ == "__main__":
    main()
