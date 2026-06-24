import os
import shutil
import random

# 1. 경로 설정 (본인의 환경에 맞게 수정하세요)
image_dir = './dataset/train/images'
label_dir = './dataset/train/labels'
move_to_dir = './dataset/under_sampled' # 제외된 파일들이 이동할 곳

# 2. 설정값
TARGET_CLASS = 0  # 언더샘플링할 클래스 (볼라드: 0)
KEEP_RATIO = 0.3  # 볼라드 전용 파일 중 남길 비율 (30%만 남기고 70%는 이동)

os.makedirs(move_to_dir + '/images', exist_ok=True)
os.makedirs(move_to_dir + '/labels', exist_ok=True)

def undersample_bollard():
    label_files = [f for f in os.listdir(label_dir) if f.endswith('.txt')]
    bollard_only_files = []

    for label_file in label_files:
        with open(os.path.join(label_dir, label_file), 'r') as f:
            lines = f.readlines()
            classes = [int(line.split()[0]) for line in lines if line.strip()]
            
            # 볼라드(0)만 포함되어 있고 다른 클래스는 없는 파일 선별
            if all(c == TARGET_CLASS for c in classes) and len(classes) > 0:
                bollard_only_files.append(label_file)

    # 섞어서 제외할 파일 선정
    random.shuffle(bollard_only_files)
    num_to_move = int(len(bollard_only_files) * (1 - KEEP_RATIO))
    files_to_move = bollard_only_files[:num_to_move]

    print(f"전체 볼라드 전용 파일: {len(bollard_only_files)}개")
    print(f"이동할 파일(제외): {len(files_to_move)}개")

    for label_name in files_to_move:
        base_name = os.path.splitext(label_name)[0]
        
        # 이미지 파일 확장자 확인 (jpg, png 등)
        img_name = None
        for ext in ['.jpg', '.jpeg', '.png']:
            if os.path.exists(os.path.join(image_dir, base_name + ext)):
                img_name = base_name + ext
                break
        
        # 파일 이동
        shutil.move(os.path.join(label_dir, label_name), os.path.join(move_to_dir, 'labels', label_name))
        if img_name:
            shutil.move(os.path.join(image_dir, img_name), os.path.join(move_to_dir, 'images', img_name))

    print("언더샘플링 완료!")

if __name__ == "__main__":
    undersample_bollard()