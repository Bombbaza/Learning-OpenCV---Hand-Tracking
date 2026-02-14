"""Public API ของแพ็กเกจ handtrack

ไฟล์นี้ทำหน้าที่รวม (re-export) สัญลักษณ์หลักที่ผู้ใช้ภายนอกควรเรียกใช้
เพื่อให้ import ได้ง่าย เช่น:

    from src.handtrack import HandTracker, count_fingers_robust
"""

from .finger_counter import GESTURE_LABELS, count_fingers_robust, simple_gesture
from .tracker import HandTracker

__all__ = [
    # ตารางแม็ปจำนวนนิ้ว -> ชื่อ gesture
    "GESTURE_LABELS",
    # ฟังก์ชันนับนิ้วแบบ robust (ใช้มุม+ระยะ)
    "count_fingers_robust",
    # ฟังก์ชันแปลงจำนวนนิ้ว -> label
    "simple_gesture",
    # คลาสหลักสำหรับ track มือในเฟรมวิดีโอ
    "HandTracker",
]
