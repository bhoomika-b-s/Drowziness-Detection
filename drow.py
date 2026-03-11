import cv2
import mediapipe as mp
import time
from pygame import mixer
import numpy as np

# ----------------------- ALERT SOUND SETUP -----------------------
mixer.init()
mixer.music.load("alarm.mp3")

def play_alarm():
    if not mixer.music.get_busy():
        mixer.music.play(-1)

def stop_alarm():
    if mixer.music.get_busy():
        mixer.music.stop()

# ----------------------- MEDIAPIPE SETUP -----------------------
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True, max_num_faces=1)

LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [263, 387, 385, 362, 380, 373]

# Mouth landmarks
UPPER_LIP = 13
LOWER_LIP = 14
LEFT_MOUTH = 78
RIGHT_MOUTH = 308

def eye_aspect_ratio(landmarks, eye_points):
    p = [landmarks[i] for i in eye_points]
    vert1 = np.linalg.norm(p[1] - p[5])
    vert2 = np.linalg.norm(p[2] - p[4])
    horiz = np.linalg.norm(p[0] - p[3])
    return (vert1 + vert2) / (2 * horiz)

def mouth_aspect_ratio(landmarks):
    top = landmarks[UPPER_LIP]
    bottom = landmarks[LOWER_LIP]
    left = landmarks[LEFT_MOUTH]
    right = landmarks[RIGHT_MOUTH]

    vertical = np.linalg.norm(top - bottom)
    horizontal = np.linalg.norm(left - right)

    return vertical / horizontal

# ----------------------- DROWSINESS VARIABLES -----------------------
EYE_CLOSED_TIME = 1.0
MOUTH_OPEN_TIME = 1.0

eye_closed_start = None
mouth_open_start = None

drowsy = False
flash_state = False
last_flash_time = 0

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    h, w = frame.shape[:2]
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = face_mesh.process(rgb)

    eyes_closed = False
    mouth_open = False

    if result.multi_face_landmarks:
        mesh = result.multi_face_landmarks[0]
        landmarks = np.array([[lm.x * w, lm.y * h] for lm in mesh.landmark])

        # -------- EAR --------
        left_ear = eye_aspect_ratio(landmarks, LEFT_EYE)
        right_ear = eye_aspect_ratio(landmarks, RIGHT_EYE)
        EAR = (left_ear + right_ear) / 2
        eyes_closed = EAR < 0.23

        # -------- MAR --------
        MAR = mouth_aspect_ratio(landmarks)
        mouth_open = MAR > 0.65

        # -------- EYE LOGIC --------
        if eyes_closed:
            if eye_closed_start is None:
                eye_closed_start = time.time()
            if time.time() - eye_closed_start >= EYE_CLOSED_TIME:
                drowsy = True
        else:
            eye_closed_start = None

        # -------- YAWNING LOGIC --------
        if mouth_open:
            if mouth_open_start is None:
                mouth_open_start = time.time()
            if time.time() - mouth_open_start >= MOUTH_OPEN_TIME:
                drowsy = True
        else:
            mouth_open_start = None

    else:
        drowsy = False
        eye_closed_start = None
        mouth_open_start = None

    # -------- RESET WHEN NORMAL --------
    if (not eyes_closed) and (not mouth_open):
        drowsy = False

    # -------- DROWSINESS ALERT --------
    if drowsy:
        play_alarm()

        # Flashing effect
        if time.time() - last_flash_time > 0.2:
            flash_state = not flash_state
            last_flash_time = time.time()

        if flash_state:
            overlay = frame.copy()
            overlay[:] = (0, 0, 255)
            frame = cv2.addWeighted(frame, 0.5, overlay, 0.5, 0)

        # Red border
        cv2.rectangle(frame, (0, 0), (w, h), (0, 0, 255), 25)

        # Main drowsiness text
        message = "DROWSINESS ALERT..."
        size = cv2.getTextSize(message, cv2.FONT_HERSHEY_SIMPLEX, 1, 3)[0]
        cv2.putText(frame, message, (w - size[0] - 20, h - 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)

        # -------- NEW: YAWN DETECTED TEXT --------
        if mouth_open:
            yawn_msg = "YAWN DETECTED..."
            ts = cv2.getTextSize(yawn_msg, cv2.FONT_HERSHEY_SIMPLEX, 1, 3)[0]
            cv2.putText(frame, yawn_msg, (20, h - 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 3)

    else:
        stop_alarm()

    cv2.imshow("Drowsiness Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()