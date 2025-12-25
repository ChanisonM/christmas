import winsound
import time
import sys

# --- พจนานุกรมตัวโน้ต (Frequency in Hz) ---
N = {
    'C5': 523, 'D5': 587, 'E5': 659, 'F5': 698, 
    'G5': 784, 'A5': 880, 'B5': 987, 'C6': 1047, 'REST': 0
}

# --- โครงสร้างเพลง (เนื้อร้อง, ตัวโน้ต, ระยะเวลา ms) ---
song_data = [
    # Jingle bells, jingle bells, jingle all the way
    ("Jingle", 'E5', 400), ("bells,", 'E5', 400), ("jingle", 'E5', 800),
    ("jingle", 'E5', 400), ("bells,", 'E5', 400), ("jingle", 'E5', 800),
    ("all", 'E5', 400), ("the", 'G5', 400), ("way!", 'C5', 600), ("(hey)", 'D5', 200), (" ", 'E5', 800),
    
    # Oh, what fun it is to ride
    ("Oh,", 'F5', 400), ("what", 'F5', 400), ("fun", 'F5', 400), ("it", 'F5', 400),
    ("is", 'F5', 400), ("to", 'E5', 400), ("ride", 'E5', 400), 
    
    # In a one-horse open sleigh
    ("In", 'E5', 200), ("a", 'E5', 200), ("one-", 'E5', 400), ("horse", 'D5', 400), 
    ("o-", 'D5', 400), ("pen", 'E5', 400), ("sleigh!", 'D5', 800), (" ", 'G5', 800),

    # Jingle bells, jingle bells, jingle all the way (รอบสอง)
    ("Jingle", 'E5', 400), ("bells,", 'E5', 400), ("jingle", 'E5', 800),
    ("jingle", 'E5', 400), ("bells,", 'E5', 400), ("jingle", 'E5', 800),
    ("all", 'E5', 400), ("the", 'G5', 400), ("way!", 'C5', 600), ("(hey)", 'D5', 200), (" ", 'E5', 800),

    # Oh, what fun it is to ride in a one-horse open sleigh (จบ)
    ("Oh,", 'F5', 400), ("what", 'F5', 400), ("fun", 'F5', 400), ("it", 'F5', 400),
    ("is", 'F5', 400), ("to", 'E5', 400), ("ride", 'E5', 400), ("in", 'E5', 200), ("a", 'E5', 200),
    ("one-", 'G5', 400), ("horse", 'G5', 400), ("o-", 'F5', 400), ("pen", 'D5', 400), ("SLEIGH!!!", 'C5', 1200)
]

print("--- 🔔 JINGLE BELLS CONCERT STARTING NOW! 🔔 ---\n")

try:
    for word, note, duration in song_data:
        # พิมพ์คำ
        sys.stdout.write(word + " ")
        sys.stdout.flush()
        
        # เล่นเสียง
        if note != 'REST':
            winsound.Beep(N[note], duration)
        else:
            time.sleep(duration / 1000)
            
        # เว้นวรรคเล็กน้อยระหว่างโน้ต
        time.sleep(0.05)

    print("\n\n" + "★" * 30)
    print("    MERRY CHRISTMAS 2025!    ")
    print("★" * 30)

except KeyboardInterrupt:
    print("\n[Music Stopped]")