"""โมดูล Tracker หลักสำหรับประมวลผลมือจากภาพ/วิดีโอ

ไฟล์นี้ออกแบบให้ระบบอื่นเรียกใช้ซ้ำได้ง่าย:
- รับภาพ 1 เฟรม
- ตรวจจับมือ + วาดผล
- คืนภาพที่ annotate แล้ว + ข้อมูล structured ของการตรวจจับ
"""

import cv2
import mediapipe as mp

from .finger_counter import count_fingers_robust, simple_gesture


class HandTracker:
    """คลาสรวม workflow ของ Hand Tracking

    พารามิเตอร์สำคัญ:
    - max_num_hands: จำนวนมือสูงสุดที่ตรวจ
    - min_detection_confidence: threshold ตอน detect มือครั้งแรก
    - min_tracking_confidence: threshold ตอน track มือต่อเนื่อง
    - mirror: กลับภาพซ้าย-ขวาแบบกระจกหรือไม่
    """

    def __init__(
        self,
        max_num_hands=2,
        min_detection_confidence=0.6,
        min_tracking_confidence=0.6,
        mirror=True,
    ):
        # เก็บคอนฟิก mirror ไว้ใช้ทุกเฟรม
        self.mirror = mirror

        # shortcut ไปยังโมดูล hands และ drawing ของ MediaPipe
        self.mp_hands = mp.solutions.hands
        self.mp_draw = mp.solutions.drawing_utils

        # สร้าง object hands สำหรับ process เฟรม
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=max_num_hands,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence,
        )

    def process_frame(self, frame):
        """ประมวลผล 1 เฟรมและคืน (annotated_frame, detections)

        detections เป็น list ของ dict เช่น:
        {
            "label": "Left" | "Right",
            "finger_count": int,
            "gesture": str,
        }
        """
        # 1) mirror ภาพเพื่อให้ผู้ใช้เห็นเหมือนกระจก
        if self.mirror:
            frame = cv2.flip(frame, 1)

        # 2) แปลง BGR -> RGB ก่อนส่งเข้า MediaPipe
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # 3) รันโมเดลตรวจจับมือ
        results = self.hands.process(rgb)

        # เก็บผลลัพธ์เชิงโครงสร้างเพื่อนำไปใช้ภายนอก
        detections = []

        # 4) ถ้าพบทั้ง landmark และ handedness ให้ประมวลผลทีละมือ
        if results.multi_hand_landmarks and results.multi_handedness:
            # ขนาดภาพใช้แปลงพิกัด normalized -> pixel
            h, w, _ = frame.shape
            for hand_lm, hand_info in zip(results.multi_hand_landmarks, results.multi_handedness):
                # label มือซ้าย/ขวา
                label = hand_info.classification[0].label

                # นับนิ้วและแปลเป็นชื่อ gesture
                finger_count = count_fingers_robust(hand_lm)
                gesture = simple_gesture(finger_count)

                # วาด skeleton ของมือ (landmark + connections)
                self.mp_draw.draw_landmarks(frame, hand_lm, self.mp_hands.HAND_CONNECTIONS)

                # ใช้ข้อมือ (landmark 0) เป็นจุด anchor สำหรับข้อความ
                wrist = hand_lm.landmark[0]
                cx, cy = int(wrist.x * w), int(wrist.y * h)
                text = f"{label} | Fingers: {finger_count} | {gesture}"

                # วาดข้อความสรุปผลบนภาพ
                cv2.putText(
                    frame,
                    text,
                    (max(10, cx - 120), max(30, cy - 20)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2,
                )

                # เพิ่มผลลัพธ์ลง list ในรูปแบบ machine-friendly
                detections.append(
                    {
                        "label": label,
                        "finger_count": finger_count,
                        "gesture": gesture,
                    }
                )

        # คืนภาพที่ annotate แล้ว และข้อมูลเชิงโครงสร้าง
        return frame, detections

    def close(self):
        """ปิด resource ของ MediaPipe Hands อย่างปลอดภัย"""
        self.hands.close()
