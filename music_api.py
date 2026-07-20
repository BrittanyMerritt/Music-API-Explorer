# Used to send requests to external APIs
import requests

# Retrieves artist information from the MusicBrainz API
def search_artist(artist):

    url = f"https://musicbrainz.org/ws/2/artist/?query=artist:{artist}&fmt=json"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

    except requests.exceptions.RequestException:
        print("MusicBrainz connection error.")
        return

    artists = data["artists"]

    print("\n🎤 Artist Information")
    print("--------------------")

    if artists:
        artist_info = artists[0]

        print(f"Name: {artist_info['name']}")
        print(f"Country: {artist_info.get('country', 'Unknown')}")
        print(f"Type: {artist_info.get('type', 'Unknown')}")

    else:
        print("No artist found.")


def search_songs(artist):
    # Retrieves song information from the iTunes Search API
    url = f"https://itunes.apple.com/search?term={artist}&media=music"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

    except requests.exceptions.RequestException:
        print("iTunes connection error.")
        return

    songs = data["results"]

    print("\n🎵 Music Results")
    print("----------------")

    if songs:
        for song in songs[:5]:
            print(f"Song: {song['trackName']}")
            print(f"Album: {song['collectionName']}")
            print(f"Genre: {song['primaryGenreName']}")
            print("----------------")

    else:
        print("No songs found.")


artist = input("Enter an artist name: ")

search_artist(artist)
search_songs(artist)