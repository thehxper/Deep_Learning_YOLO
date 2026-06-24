import cv2
import os

def extract_frames(video_path, save_dir, interval=10):
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)
        
    cap = cv2.VideoCapture(video_path)
    count = 0
    saved_count = 0
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        
        # 모든 프레임을 다 뽑으면 너무 많으므로 interval(예: 10프레임)마다 한 장 저장
        if count % interval == 0:
            frame_name = os.path.join(save_dir, f"frame_{saved_count:05d}.jpg")
            cv2.imwrite(frame_name, frame)
            saved_count += 1
        count += 1
        
    cap.release()
    print(f"추출 완료: 총 {saved_count}장의 이미지가 {save_dir}에 저장되었습니다.")

# 사용 예시
extract_frames('road_choi.mp4', 'dataset2/images', interval=15)