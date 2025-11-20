import time
import sys

def print_lyrics():
    lyrics = [
        "And if you go, ",
        "I wanna go with you ",
        "And if you die,",
        "I wanna die with you ",
        "Take your hand and walk away",
        "♪"
    ]

    delays = [
        1.78,
        1.73,
        2.1,
        1.71,
        2.3,
        0.5
    ]

    print("\n 🌹 Lonely Day – System Of A Down 🌹\n")
    time.sleep(1)

    for i, line in enumerate(lyrics):

        if line == "Take your hand and walk away":

            w1 = "Taaaaake"
            w2 = "yoooour"
            w3 = "haaaand"
            w4 = "and"
            w5 = "waaalk"
            w6 = "awaaaaaaaay"

            # --- INDIVIDUAL SPEEDS ---
            s1 = 0.24   # "Taaaaaake"
            s2 = 0.06   # "yoooour"
            s3 = 0.14   # "haaaand"
            s4 = 0.14   # "and"
            s5 = 0.20   # "waaalk"
            s6 = 0.15   # "awaaaaaaaay"

            # PRINT WORD BY WORD WITH SPACES
            def type_word(word, speed):
                for char in word:
                    sys.stdout.write(char)
                    sys.stdout.flush()
                    time.sleep(speed)
                sys.stdout.write(" ")

            # --- ORDER OF VOCAL LINE ---
            type_word(w1, s1)
            type_word(w2, s2)
            type_word(w3, s3)
            type_word(w4, s4)
            type_word(w5, s5)
            type_word(w6, s6)

            print()

        else:
            for char in line:
                sys.stdout.write(char)
                sys.stdout.flush()
                time.sleep(0.070)
            print()

        time.sleep(delays[i])

print_lyrics()
