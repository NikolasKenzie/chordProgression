import cv2
import mediapipe as mp
import math
import time
import threading
import pygame

pygame.mixer.init()


mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    model_complexity=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

def get_distance(p1, p2):
    return math.sqrt((p1[1] - p2[1])**2 + (p1[2] - p2[2])**2)

def play_sound(path):
    sound = pygame.mixer.Sound(path)
    sound.play(maxtime=1500)

def handle_sound(value_leftHand, value_rightHand):
    if value_leftHand is not None and value_rightHand is not None:
        match value_leftHand:
            case "C":
                if value_rightHand == "thumb":
                    threading.Thread(target=play_sound, args=("sound/1/1 bass.wav",)).start()
                elif value_rightHand == "index":
                    threading.Thread(target=play_sound, args=("sound/1/1 index.wav",)).start()
                elif value_rightHand == "middle":
                    threading.Thread(target=play_sound, args=("sound/1/1 middle.wav",)).start()
                elif value_rightHand == "ring":
                    threading.Thread(target=play_sound, args=("sound/1/1 ring.wav",)).start()

            case "Dm":
                if value_rightHand == "thumb":
                    threading.Thread(target=play_sound, args=("sound/2/2 bass.wav",)).start()
                elif value_rightHand == "index":
                    threading.Thread(target=play_sound, args=("sound/2/2 index.wav",)).start()
                elif value_rightHand == "middle":
                    threading.Thread(target=play_sound, args=("sound/2/2 middle.wav",)).start()
                elif value_rightHand == "ring":
                    threading.Thread(target=play_sound, args=("sound/2/2 ring.wav",)).start()
            case "Em":
                if value_rightHand == "thumb":
                    threading.Thread(target=play_sound, args=("sound/3/3 bass.wav",)).start()
                elif value_rightHand == "index":
                    threading.Thread(target=play_sound, args=("sound/3/3 index.wav",)).start()
                elif value_rightHand == "middle":
                    threading.Thread(target=play_sound, args=("sound/3/3 middle.wav",)).start()
                elif value_rightHand == "ring":
                    threading.Thread(target=play_sound, args=("sound/3/3 ring.wav",)).start()
            case "F":
                if value_rightHand == "thumb":
                    threading.Thread(target=play_sound, args=("sound/4/4 bass.wav",)).start()
                elif value_rightHand == "index":
                    threading.Thread(target=play_sound, args=("sound/4/4 index.wav",)).start()
                elif value_rightHand == "middle":
                    threading.Thread(target=play_sound, args=("sound/4/4 middle.wav",)).start()
                elif value_rightHand == "ring":
                    threading.Thread(target=play_sound, args=("sound/4/4 ring.wav",)).start()
            case "G":
                if value_rightHand == "thumb":
                    threading.Thread(target=play_sound, args=("sound/5/5 bass.wav",)).start()
                elif value_rightHand == "index":
                    threading.Thread(target=play_sound, args=("sound/5/5 index.wav",)).start()
                elif value_rightHand == "middle":
                    threading.Thread(target=play_sound, args=("sound/5/5 middle.wav",)).start()
                elif value_rightHand == "ring":
                    threading.Thread(target=play_sound, args=("sound/5/5 ring.wav",)).start()
            case "Am":
                if value_rightHand == "thumb":
                    threading.Thread(target=play_sound, args=("sound/6/6 bass.wav",)).start()
                elif value_rightHand == "index":
                    threading.Thread(target=play_sound, args=("sound/6/6 index.wav",)).start()
                elif value_rightHand == "middle":
                    threading.Thread(target=play_sound, args=("sound/6/6 middle.wav",)).start()
                elif value_rightHand == "ring":
                    threading.Thread(target=play_sound, args=("sound/6/6 ring.wav",)).start()

def handle_hand(all_landmarks, label):
    
    dist_thumb  = get_distance(all_landmarks[4], all_landmarks[2])
    dist_index  = get_distance(all_landmarks[8], all_landmarks[5])
    dist_middle = get_distance(all_landmarks[12], all_landmarks[9])
    dist_ring   = get_distance(all_landmarks[16], all_landmarks[13])
    dist_pinky  = get_distance(all_landmarks[20], all_landmarks[17])

    
    index_up  = all_landmarks[8][2]  < all_landmarks[6][2]
    middle_up = all_landmarks[12][2] < all_landmarks[10][2]
    ring_up   = all_landmarks[16][2] < all_landmarks[14][2]
    pinky_up  = all_landmarks[20][2] < all_landmarks[18][2]
    thumb_open = dist_thumb > 40


    if label == "Right":
        if dist_thumb < 40 and index_up and middle_up and ring_up:
            return 'thumb'
        elif dist_index < 65 and middle_up and ring_up:
            return 'index'
        elif dist_middle < 65 and index_up and ring_up:
            return 'middle'
        elif dist_ring < 60 and index_up and middle_up:
            return 'ring'
        return "none"

    if label == "Left":
        if thumb_open and index_up and middle_up and ring_up and pinky_up:
            return 'G'
        elif index_up and middle_up and ring_up and pinky_up and not thumb_open:
            return 'F'
        elif index_up and middle_up and ring_up and not pinky_up:
            return 'Em'
        elif index_up and middle_up and not ring_up and not pinky_up:
            return 'Dm'
        # elif thumb_open and index_up and not middle_up and not ring_up and not pinky_up:
        #     return 'C7'
        elif index_up and not middle_up and not ring_up and not pinky_up and not thumb_open:
            return 'C'
        elif thumb_open and not index_up and not middle_up and not ring_up and not pinky_up:
            return 'Am'
        return "none"

    return None
# url = "http://192.168.1.2:4747/mjpegfeed"
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

while True:
    success, frame = cap.read()
    if not success: break

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    final_dict = {"Left": None, "Right": None}

    if results.multi_hand_landmarks and results.multi_handedness:
        for hand_landmarks, handedness in zip(results.multi_hand_landmarks, results.multi_handedness):
            
            all_landmarks = []
            hand_side = handedness.classification[0].label

            for id, lm in enumerate(hand_landmarks.landmark):
                h, w, c = frame.shape
                cx, cy = int(lm.x * w), int(lm.y * h)
                all_landmarks.append([id, cx, cy])
            
            
            shape = handle_hand(all_landmarks, hand_side)
            final_dict[hand_side] = shape
            handle_sound(final_dict.get('Left'), final_dict.get('Right'))

            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    print(f"hand shape: {final_dict}")
    
    
    cv2.putText(frame, f"L: {final_dict['Left']}", (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
    cv2.putText(frame, f"R: {final_dict['Right']}", (10, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    cv2.imshow("Hand Tracking", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'): 
        break

cap.release()
cv2.destroyAllWindows()