from flask import Flask, render_template, request, Response, redirect, url_for
import cv2
import mediapipe as mp
import numpy as np
import pyttsx3

app = Flask(__name__)

# Mediapipe setup
mp_drawing = mp.solutions.drawing_utils
mp_pose = mp.solutions.pose

# Voice engine
engine = pyttsx3.init()
engine.setProperty('rate', 170)
engine.setProperty('volume', 1.0)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def calculate_angle(a, b, c):
    a, b, c = np.array(a), np.array(b), np.array(c)
    radians = np.arctan2(c[1]-b[1], c[0]-b[0]) - np.arctan2(a[1]-b[1], a[0]-b[0])
    angle = np.abs(radians * 180.0 / np.pi)
    if angle > 180.0:
        angle = 360 - angle
    return angle

# Global variables
camera_source = 0
exercise_type = None

def generate_frames():
    global camera_source, exercise_type

    cap = cv2.VideoCapture(camera_source)
    counter, stage, last_feedback = 0, None, ""

    with mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5) as pose:
        while cap.isOpened():
            success, frame = cap.read()
            if not success:
                break

            frame = cv2.flip(frame, 1)
            image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = pose.process(image)

            image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

            try:
                lm = results.pose_landmarks.landmark
                shoulder = [lm[mp_pose.PoseLandmark.RIGHT_SHOULDER.value].x,
                            lm[mp_pose.PoseLandmark.RIGHT_SHOULDER.value].y]
                elbow = [lm[mp_pose.PoseLandmark.RIGHT_ELBOW.value].x,
                         lm[mp_pose.PoseLandmark.RIGHT_ELBOW.value].y]
                wrist = [lm[mp_pose.PoseLandmark.RIGHT_WRIST.value].x,
                         lm[mp_pose.PoseLandmark.RIGHT_WRIST.value].y]
                hip = [lm[mp_pose.PoseLandmark.RIGHT_HIP.value].x,
                       lm[mp_pose.PoseLandmark.RIGHT_HIP.value].y]
                knee = [lm[mp_pose.PoseLandmark.RIGHT_KNEE.value].x,
                        lm[mp_pose.PoseLandmark.RIGHT_KNEE.value].y]
                ankle = [lm[mp_pose.PoseLandmark.RIGHT_ANKLE.value].x,
                         lm[mp_pose.PoseLandmark.RIGHT_ANKLE.value].y]

                feedback = ""

                if exercise_type == 'pushups':
                    elbow_angle = calculate_angle(shoulder, elbow, wrist)
                    back_angle = calculate_angle(shoulder, hip, ankle)

                    if back_angle < 160:
                        feedback = "Keep your back straight"
                    elif elbow_angle > 160:
                        feedback = "Push-up up"
                        if stage == 'down':
                            stage = 'up'
                            counter += 1
                            speak(f"Count {counter}")
                    elif elbow_angle < 90:
                        feedback = "Push-up down"
                        if stage != 'down':
                            stage = 'down'

                elif exercise_type == 'squats':
                    knee_angle = calculate_angle(hip, knee, ankle)
                    if knee_angle > 160:
                        feedback = "Stand up"
                        if stage == 'down':
                            stage = 'up'
                            counter += 1
                            speak(f"Count {counter}")
                    elif knee_angle < 90:
                        feedback = "Go down squat"
                        if stage != 'down':
                            stage = 'down'
                    else:
                        feedback = "Hold squat"

                elif exercise_type == 'lunges':
                    lunge_angle = calculate_angle(hip, knee, ankle)
                    if lunge_angle > 160:
                        feedback = "Lunge up"
                        if stage == 'down':
                            stage = 'up'
                            counter += 1
                            speak(f"Count {counter}")
                    elif lunge_angle < 100:
                        feedback = "Lunge down"
                        if stage != 'down':
                            stage = 'down'
                    else:
                        feedback = "Hold lunge"

                if feedback != "" and feedback != last_feedback:
                    speak(feedback)
                    last_feedback = feedback

                cv2.putText(image, f'Count: {counter}', (20, 50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)
                cv2.putText(image, f'{feedback}', (20, 100),
                            cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 0, 0), 2)

            except:
                pass

            if results.pose_landmarks:
                mp_drawing.draw_landmarks(image, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)

            ret, buffer = cv2.imencode('.jpg', image)
            frame = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

    cap.release()

@app.route("/", methods=["GET", "POST"])
def index():
    global camera_source, exercise_type
    if request.method == "POST":
        camera_option = request.form["camera"]
        exercise_type = request.form["exercise"]

        if camera_option == "webcam":
            camera_source = 0
        elif camera_option == "ipcam":
            camera_source = request.form["ip_address"]

        return redirect(url_for("video_feed"))

    return render_template("index.html")

@app.route("/video_feed")
def video_feed():
    return Response(generate_frames(), mimetype="multipart/x-mixed-replace; boundary=frame")

if __name__ == "__main__":
    app.run(debug=True)
