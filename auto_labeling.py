from ultralytics import YOLO
import os

# 1. 모델 로드
model = YOLO('yolo11n.pt') 

def start_auto_label():
    image_dir = './dataset/images'  # 사진들이 들어있는 폴더
    
    # 2. 예측 및 자동 라벨 저장
    # save_txt=True: TXT 파일 생성
    # exist_ok=True: 기존 폴더가 있어도 덮어쓰기/추가
    results = model.predict(
        source=image_dir, 
        save_txt=True, 
        conf=0.3,           # 0.3 이상의 확신이 있는 것만 라벨링
        exist_ok=True
    )
    
    print("분석 완료! 결과 폴더를 확인하세요.")

if __name__ == '__main__':
    start_auto_label()