import time
from threading import Thread
import sys  # Make sure sys is imported

def animate_text(text, delay=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def sing_lyric(lyric, delay, speed, line_delay=0):
    time.sleep(delay)
    animate_text(lyric, speed)
    time.sleep(line_delay)

def sing_song():
    lyrics = [
        ("Sudah terbiasa terjadi tanteee", 0.09),
        ("Teman datang cuma kalo butuh saja...", 0.08),
        ("Coba kalau lagi susah...", 0.15),
        ("Mereka semua menghilaaanggg...", 0.15)
    ]
    delays = [0.3, 2.5, 5.8, 9.5]  # Adjusted to match the length of lyrics
    threads = []
    
    for i in range(len(lyrics)):
        lyric, speed = lyrics[i]  # Unpacking the tuple
        t = Thread(target=sing_lyric, args=(lyric, delays[i], speed))
        threads.append(t)
        t.start()
    
    for thread in threads:
        thread.join()

sing_song()

