"""โมดูลนับนิ้วและแปล gesture

แนวคิดหลัก:
1) ใช้มุมข้อนิ้ว (joint angle) เพื่อบอกว่านิ้วเหยียดหรือไม่
2) ใช้ระยะจากข้อมือประกอบ เพื่อลด false positive
3) สรุปเป็นจำนวนที่เหยียด แล้วแม็ปเป็น label เช่น FIST, ONE, TWO
"""

from .geometry import angle_2d, distance_2d

# ดัชนีปลายนิ้วใน MediaPipe Hands (thumb, index, middle, ring, pinky)
TIP_IDS = [4, 8, 12, 16, 20]

# ตารางแปลง "จำนวนนิ้ว" -> "ชื่อ gesture"
GESTURE_LABELS = {
    0: "FIST",
    1: "ONE",
    2: "TWO",
    3: "THREE",
    4: "FOUR",
    5: "OPEN_HAND",
}


def count_fingers_robust(hand_landmarks):
    """นับจำนวนนิ้วที่เหยียดด้วยวิธี robust (มุม + ระยะ)

    ข้อดีของวิธีนี้:
    - ทนต่อการหมุน/เอียงมือดีกว่าการดู x/y ตรง ๆ
    - ลดอาการนับเกินเมื่อพลิกฝ่ามือ/หลังมือ
    """
    # landmark ทั้ง 21 จุดของมือ
    lm = hand_landmarks.landmark
    # เก็บผลแต่ละนิ้ว: 1=เหยียด, 0=งอ
    fingers = []

    # ---------- Thumb ----------
    # ใช้มุม CMC(1)-IP(3)-TIP(4)
    thumb_angle = angle_2d(lm[1], lm[3], lm[4])
    # ใช้ข้อมือเป็นศูนย์กลางอ้างอิงแบบง่าย
    palm_center = lm[0]
    # ปลายนิ้วโป้งควรไกลจากข้อมือมากกว่า IP อย่างมีนัยสำคัญ
    thumb_tip_far = distance_2d(lm[4], palm_center) > distance_2d(lm[3], palm_center) * 1.05
    # เงื่อนไขนิ้วโป้งเหยียด: มุมกว้าง + ระยะผ่าน
    fingers.append(1 if (thumb_angle > 150 and thumb_tip_far) else 0)

    # ---------- Index, Middle, Ring, Pinky ----------
    # threshold มุมที่ถือว่า "เหยียด"
    angle_threshold = 155
    # (mcp, pip, tip) ของนิ้วทั้งสี่
    finger_triplets = [(5, 6, 8), (9, 10, 12), (13, 14, 16), (17, 18, 20)]
    for mcp_id, pip_id, tip_id in finger_triplets:
        # มุมข้อ PIP
        angle = angle_2d(lm[mcp_id], lm[pip_id], lm[tip_id])
        # ระยะปลายนิ้วเทียบกับข้อ PIP ต้องมากพอ
        tip_far = distance_2d(lm[tip_id], palm_center) > distance_2d(lm[pip_id], palm_center) * 1.03
        # เงื่อนไขเหยียด
        fingers.append(1 if (angle > angle_threshold and tip_far) else 0)

    # คืนจำนวนนิ้วที่เหยียดทั้งหมด
    return sum(fingers)


def simple_gesture(finger_count):
    """แปลงจำนวนนิ้วเป็นชื่อ gesture พร้อม validation"""
    # รองรับกรณี input ไม่ใช่ int ตรง ๆ (เช่น numpy scalar)
    try:
        count = int(finger_count)
    except (TypeError, ValueError):
        # แปลงไม่ได้ถือว่าไม่รู้จัก gesture
        return "UNKNOWN"
    # lookup จาก mapping table ถ้าไม่เจอ key ก็ UNKNOWN
    return GESTURE_LABELS.get(count, "UNKNOWN")
