from ultralytics import YOLO
import cv2
from collections import deque

# 1. 모델 로드 및 GPU 최적화
model = YOLO(r'C:\Users\KDT61\Desktop\Work\01_Project\07_Deep_Learning\01_Py\runs\detect\01_Py\road30\weights\best.pt')
model.to('cuda') # GPU 사용 강제

video_path = 'road.mp4'
cap = cv2.VideoCapture(video_path)

# 거리 및 필터 설정은 동일
FOCAL_LENGTH = 500
REAL_BOLLARD_HEIGHT = 80
distance_history = {}

while cap.isOpened():
    success, frame = cap.read()
    if not success: break

    # --- [속도 최적화 핵심 설정] ---
    results = model.predict(
        frame, 
        imgsz=640,     # 추론 해상도를 낮춰 연산량 감소
        conf=0.1,      # 너무 낮은 conf는 연산만 늘리므로 0.1로 상향
        half=True,     # FP16 연산 (GPU 가속)
        device=0,      # GPU 0번 사용
        verbose=False  # 터미널 로그 출력 생략
    )
    # ----------------------------

    img = frame
    for r in results:
        for box in r.boxes:
            cls = int(box.cls)
            conf = float(box.conf)
            x1, y1, x2, y2 = map(int, box.xyxy[0])

            # 볼라드 거리 계산 로직 (기존과 동일)
            if cls == 0:
                pixel_height = y2 - y1
                if pixel_height > 0:
                    current_dist = (REAL_BOLLARD_HEIGHT * FOCAL_LENGTH) / pixel_height / 100
                    obj_key = f"{cls}_{x1//100}_{y1//100}" # 구역을 넓혀 매칭 안정화
                    
                    if obj_key not in distance_history:
                        distance_history[obj_key] = deque(maxlen=5) # 10개에서 5개로 줄여 반응속도 향상
                    
                    distance_history[obj_key].append(current_dist)
                    smooth_dist = sum(distance_history[obj_key]) / len(distance_history[obj_key])

                    cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
                    cv2.putText(img, f"{smooth_dist:.1f}m", (x1, y1 - 10), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            
            elif cls in [1, 2]: # 횡단보도, 보도블록
                name = "Crosswalk" if cls == 1 else "Block"
                cv2.rectangle(img, (x1, y1), (x2, y2), (255, 165, 0), 2)

    cv2.imshow("Fast Optimized Detection", img)
    if cv2.waitKey(1) & 0xFF == ord('q'): # waitKey를 1로 줄여 즉시 갱신
        break

cap.release()
cv2.destroyAllWindows()