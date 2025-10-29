import cv2
import mediapipe as mp
import numpy as np
import keyboard


def calculate_angle(a, b, c):
    a = np.array(a)  # First
    b = np.array(b)  # Mid
    c = np.array(c)  # End

    radians = np.arctan2(c[1]-b[1], c[0]-b[0]) - \
        np.arctan2(a[1]-b[1], a[0]-b[0])
    angle = np.abs(radians*180.0/np.pi)

    if angle > 180.0:
        angle = 360-angle

    return angle


def ask_for_exercise_choice():
    global exercise_choice
    print("เลือกท่าออกกำลังกาย:")
    print("กด r เพื่อนับใหม่/เปลี่ยนท่าใหม่")
    print("1. ท่าลุกนั่ง")
    print("2. ท่ายกดรัมเบล")
    print("3. ท่ากระโดดตบ")
    print("4. ท่า pushups")
    exercise_choice = input("เลือกหมายเลขท่าที่คุณต้องการ (1/4): ")


def select_exercise():
    print("เลือกท่าออกกำลังกาย:")
    print("กด r เพื่อนับใหม่/เปลี่ยนท่าใหม่")
    print("1. ท่าลุกนั่ง")
    print("2. ท่ายกดรัมเบล")
    print("3. ท่ากระโดดตบ")
    print("4. ท่า pushups")
    choice = input("เลือกหมายเลขท่าที่คุณต้องการ (1/4): ")
    return choice

#เลือกท่าออกกำลังกาย
exercise_choice = select_exercise()



mp_drawing = mp.solutions.drawing_utils
mp_pose = mp.solutions.pose

cap = cv2.VideoCapture(0)

#ตัวแปรตัวนับ 
counter_l = 0
counter_r = 0
stage_l = None
stage_r = None
stage_pushups = None
counter_pushups = None

#รีเซตจำนวน
def reset_counters():
    global counter_l, counter_r,counter_pushups, stage_pushups
    counter_l = 0
    counter_r = 0
    counter_pushups = 0
    ask_for_exercise_choice()

# Setup mediapipe instance (ตั้งค่าอินสแตนซ์ mediapipe)
with mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5) as pose:
    while cap.isOpened():
        ret, frame = cap.read()

        # Recolor image to RGB (เปลี่ยนสีภาพเป็น RGB)
        image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        image = cv2.flip(image, 1)
        image.flags.writeable = False

        # Make detection (ทำการตรวจจับ)
        results = pose.process(image)

        # Recolor back to BGR (เปลี่ยนสีกลับเป็น BGR)
        image.flags.writeable = True
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

        # Extract landmarks (แยกจุดสังเกต)
        try:
            landmarks = results.pose_landmarks.landmark

            # Get coordinates (รับพิกัด)
            
            #พิกัด ต้นขา เข่า ข้อเท้า
            # left 
            lhip = [landmarks[mp_pose.PoseLandmark.LEFT_HIP.value].x,
                         landmarks[mp_pose.PoseLandmark.LEFT_HIP.value].y]
            lknee = [landmarks[mp_pose.PoseLandmark.LEFT_KNEE.value].x,
                      landmarks[mp_pose.PoseLandmark.LEFT_KNEE.value].y]
            lankle = [landmarks[mp_pose.PoseLandmark.LEFT_ANKLE.value].x,
                      landmarks[mp_pose.PoseLandmark.LEFT_ANKLE.value].y]
            # right
            rhip = [landmarks[mp_pose.PoseLandmark.RIGHT_HIP.value].x,
                         landmarks[mp_pose.PoseLandmark.RIGHT_HIP.value].y]
            rknee = [landmarks[mp_pose.PoseLandmark.RIGHT_KNEE.value].x,
                      landmarks[mp_pose.PoseLandmark.RIGHT_KNEE.value].y]
            rankle = [landmarks[mp_pose.PoseLandmark.RIGHT_ANKLE.value].x,
                      landmarks[mp_pose.PoseLandmark.RIGHT_ANKLE.value].y]

            #พิกัด หัวไหล่ ศอก ข้อมือ
             # left
            lshoulder = [landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value].x,
                         landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value].y]
            lelbow = [landmarks[mp_pose.PoseLandmark.LEFT_ELBOW.value].x,
                      landmarks[mp_pose.PoseLandmark.LEFT_ELBOW.value].y]
            lwrist = [landmarks[mp_pose.PoseLandmark.LEFT_WRIST.value].x,
                      landmarks[mp_pose.PoseLandmark.LEFT_WRIST.value].y]
            # right
            rshoulder = [landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER.value].x,
                         landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER.value].y]
            relbow = [landmarks[mp_pose.PoseLandmark.RIGHT_ELBOW.value].x,
                      landmarks[mp_pose.PoseLandmark.RIGHT_ELBOW.value].y]
            rwrist = [landmarks[mp_pose.PoseLandmark.RIGHT_WRIST.value].x,
                      landmarks[mp_pose.PoseLandmark.RIGHT_WRIST.value].y]



            # Calculate angle
            
            #ต้นขา เข่า ข้อเท้า
            l_angle_knee = calculate_angle(lhip, lknee, lankle)
            r_angle_knee = calculate_angle(rhip, rknee, rankle)
            #หัวไหล่ ศอก ข้อมือ
            l_angle_elbow = calculate_angle(lshoulder, lelbow, lwrist)
            r_angle_elbow = calculate_angle(rshoulder, relbow, rwrist)

            # Visualize angle (เห็นภาพมุม)
            if exercise_choice == '1':
                cv2.putText(image, str(l_angle_knee),
                        tuple(np.multiply(lknee, [640, 480]).astype(int)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,
                                                        255, 255), 2, cv2.LINE_AA
                        )

                cv2.putText(image, str(r_angle_knee),
                        tuple(np.multiply(rknee, [640, 480]).astype(int)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,
                                                        255, 255), 2, cv2.LINE_AA
                        )
            
            elif exercise_choice == '2':
                cv2.putText(image, str(l_angle_elbow),
                        tuple(np.multiply(lelbow, [640, 480]).astype(int)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,
                                                        255, 255), 2, cv2.LINE_AA
                        )

                cv2.putText(image, str(r_angle_elbow),
                        tuple(np.multiply(relbow, [640, 480]).astype(int)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,
                                                        255, 255), 2, cv2.LINE_AA
                        )

            elif exercise_choice == '3':
                cv2.putText(image, str(l_angle_elbow),
                        tuple(np.multiply(lelbow, [640, 480]).astype(int)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,
                                                        255, 255), 2, cv2.LINE_AA
                        )

                cv2.putText(image, str(r_angle_elbow),
                        tuple(np.multiply(relbow, [640, 480]).astype(int)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,
                                                        255, 255), 2, cv2.LINE_AA
                        )

            elif exercise_choice == '4':
                cv2.putText(image, str(l_angle_knee),
                        tuple(np.multiply(lknee, [640, 480]).astype(int)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,
                                                        255, 255), 2, cv2.LINE_AA
                        )

                cv2.putText(image, str(r_angle_knee),
                        tuple(np.multiply(rknee, [640, 480]).astype(int)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,
                                                        255, 255), 2, cv2.LINE_AA
                        )




            if keyboard.is_pressed('r'):
                reset_counters()
          


            #ท่าลุกนั่ง
            if exercise_choice == '1':
                if l_angle_knee < 150 and r_angle_knee < 150:
                    stage_l = "down"
                    stage_r = "down"
                if l_angle_knee > 170 and  r_angle_knee > 170 and (stage_l == 'down' or stage_r == 'down'):
                    stage_l = "up"
                    stage_r = "up"
                    counter_l += 1  
                    counter_r += 1
                
                
             #ท่ายกดรัมเบล
            elif exercise_choice == '2':
                if l_angle_elbow > 160:
                    stage_l = "down"
                if l_angle_elbow< 30 and stage_l == 'down':
                    stage_l = "up"
                    counter_l += 1
                

                if r_angle_elbow> 160:
                    stage_r = "down"
                if r_angle_elbow< 30 and stage_r == 'down':
                    stage_r = "up"
                    counter_r += 1
            
              #ท่ากระโดดตบ
            elif exercise_choice == '3':
                if l_angle_elbow < 150 and r_angle_elbow < 150:
                    stage_l = "up"
                    stage_r = "up"
                if l_angle_elbow > 170 and  r_angle_elbow > 170 and (stage_l == 'up' or stage_r == 'up'):
                    stage_l = "down"
                    stage_r = "down"
                    counter_l += 1  
                    counter_r += 1
            #ท่าpush-up
            elif exercise_choice == '4':
                if l_angle_knee < 150 and r_angle_knee < 150:
                    stage_l = "down"
                    stage_r = "down"
                if l_angle_knee > 170 and r_angle_knee > 170 and (stage_l == 'down' or stage_r == 'down'):
                    stage_l = "up"
                    stage_r = "up"
                    counter_l += 1  
                    counter_r += 1


            if keyboard.is_pressed('r'):
                reset_counters()

        except:
            pass

        
        # Setup status box (ตั้งค่า box)
        
        cv2.rectangle(image, (0, 0), (225, 73), (245, 117, 16), -1)
        cv2.rectangle(image, (800, 0), (225, 73), (245, 117, 16), -1)
        
        
        cv2.putText(image, 'REPS', (60, 12),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
        cv2.putText(image, str(counter_r),
                    (10, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 2, cv2.LINE_AA)

        
        cv2.putText(image, 'STAGE', (120, 12),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
        cv2.putText(image, stage_r,
                    (100, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 2, cv2.LINE_AA)
        
        
        cv2.putText(image, 'REPS', (480, 12),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
        cv2.putText(image, str(counter_l),
                    (390, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 2, cv2.LINE_AA)

       
        
        cv2.putText(image, 'STAGE', (540, 12),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)
        cv2.putText(image, stage_l,
                    (480, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 2, cv2.LINE_AA)

        # Render detections (การตรวจจับการเรนเดอร์)
        mp_drawing.draw_landmarks(image, results.pose_landmarks, mp_pose.POSE_CONNECTIONS,
                                  mp_drawing.DrawingSpec(
                                      color=(245, 117, 66), thickness=2, circle_radius=2),
                                  mp_drawing.DrawingSpec(
                                      color=(245, 66, 230), thickness=2, circle_radius=2)
                                  )

        cv2.imshow('Mediapipe Feed', image)

        if cv2.waitKey(10) & 0xFF == ord('q'): #ปิดโปรแกรมกด q
            break

    cap.release()
    cv2.destroyAllWindows()
