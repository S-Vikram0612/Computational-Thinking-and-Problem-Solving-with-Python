'''
A music application stores song titles and durations in two lists:
songs = ["Shape of You", "Believer", "Perfect", "Memories"]
duration = [4.2, 3.4, 4.4, 3.1]
a) Combine the lists into a dictionary using zip().
b) Display each song and its duration.
c) Find the longest song.
d) Display songs shorter than four minutes.
e) Calculate the total playlist duration.
'''

songs = ["Shape of You", "Believer", "Perfect", "Memories"]
duration = [4.2, 3.4, 4.4, 3.1]
playlist = dict(zip(songs, duration))
for song, minutes in playlist.items():
    print(song, "-", minutes, "minutes")
longest = max(playlist, key=playlist.get)
short_songs = [song for song, minutes in playlist.items() if minutes < 4]
total_duration = sum(playlist.values())
print("Longest song:", longest)
print("Songs under four minutes:", short_songs)
print("Total duration:", total_duration, "minutes")
