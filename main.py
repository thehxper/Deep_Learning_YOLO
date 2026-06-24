import cv2
import numpy as np
from ultralytics import YOLO

# 1. 학습된 모델 또는 기본 모델 로드
# 학습 완료 후에는 'runs/detect/path_to_store/weights/best.pt'로 경로 변경
model = YOLO(r'C:\Users\KDT61\Desktop\Work\01_Project\07_Deep_Learning\01_Py\runs\detect\01_Py\road5\weights\best.pt') 

# 2. 촬영한 영상 로드
video_path = 'road.mp4' 
cap = cv2.VideoCapture(video_path)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret: break

    h, w, _ = frame.shape
    
    # [ADAS 로직 응용] ROI 설정 - 보행자 발밑 위주 (화면 하단)
    # 기존 코드의 vertices 설정을 보행자 시점에 맞게 조정
    roi_limit = int(h * 0.5) 
    
    # 3. YOLO 분석
    results = model.predict(frame, conf=0.5, verbose=False)
    
    for result in results[0].boxes:
        x1, y1, x2, y2 = result.xyxy[0].cpu().numpy()
        label = model.names[int(result.cls[0])]
        
        # [ADAS 로직 응용] 거리 및 위험도 판단
        # 객체의 하단(y2)이 화면 아래쪽에 있을수록 사용자에게 가까운 것
        distance_factor = y2 / h
        
        if distance_factor > 0.85: # 매우 가까움
            color = (0, 0, 255) # 빨간색
            msg = "STOP / DANGER"
        elif distance_factor > 0.65: # 주의 필요
            color = (0, 255, 255) # 노란색
            msg = "CAUTION"
        else:
            color = (0, 255, 0) # 초록색
            msg = "SAFE"

        # 시각화 (Bounding Box & Info)
        cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), color, 2)
        cv2.putText(frame, f"{label} - {msg}", (int(x1), int(y1)-10), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

    # [ADAS 로직 응용] 화면 중앙 가이드 라인 (사용자가 똑바로 걷고 있는지 확인)
    cv2.line(frame, (int(w/2), h), (int(w/2), int(h*0.7)), (255, 0, 0), 2)
    cv2.putText(frame, "Center Guide", (int(w/2)-50, h-10), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)

    cv2.imshow('Pedestrian Vision System', frame)
    
    if cv2.waitKey(20) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()