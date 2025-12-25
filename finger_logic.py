

def get_finger_states(landmarks):
    if landmarks is None:
        return None

    tips = [4, 8, 12, 16, 20]
    joints = [2, 6, 10, 14, 18]

    fingers = []

    # Thumb (x comparison)
    fingers.append(1 if landmarks[tips[0]].x < landmarks[joints[0]].x else 0)

    # Other fingers (y comparison)
    for i in range(1, 5):
        fingers.append(1 if landmarks[tips[i]].y < landmarks[joints[i]].y else 0)

    return fingers
