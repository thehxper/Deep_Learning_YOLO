from ultralytics import YOLO

# 1. 모델 로드 (가장 가벼운 nano 버전 추천)
model = YOLO('yolo11n.pt').to('cuda')

def train_pedestrian_model():
    # 2. 학습 실행
    model.train(
    data='data.yaml', 
    epochs=50,
    imgsz=640, 
    batch=16,
    device=0,
    workers=8,  # 내 CPU 코어 수에 맞춰 설정 (보통 4~8 권장)
    project='01_Py',
    close_mosaic=20, # 마지막 20 에포크는 모자이크를 꺼서 횡단보도 형태 보존
    patience=15,
    name='road',
    save=True,
    cache=False

)

    print("학습이 완료되었습니다.")

if __name__ == '__main__':
    train_pedestrian_model()