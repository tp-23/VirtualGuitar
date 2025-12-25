import cv2

from hand_tracker import HandTracker
from finger_logic import get_finger_states
from chord_mapper import get_chord
from sound_player import SoundPlayer

cap = cv2.VideoCapture(0)

tracker = HandTracker()
player = SoundPlayer()

while True:
    success, frame = cap.read()
    if not success:
        break

    frame, landmarks = tracker.detect(frame)

    fingers = get_finger_states(landmarks)
    chord = get_chord(fingers)

    if chord:
        cv2.putText(frame, f"Chord: {chord}", (20, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)
        player.play(chord)

    cv2.imshow("Virtual Guitar", frame)

    # 🔑 PRESS Q TO CLOSE WINDOW
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
