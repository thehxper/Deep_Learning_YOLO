import json
import os

def convert_labelme_to_yolo_simple(json_dir, save_dir, classes):
    # 저장 폴더 생성
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)

    # 폴더 내 모든 JSON 파일 대상 (choi_ 가 있든 없든 다 가져옴)
    json_files = [f for f in os.listdir(json_dir) if f.endswith('.json')]
    
    if not json_files:
        print(f"❌ '{json_dir}' 폴더에 변환할 JSON 파일이 없습니다.")
        return

    count = 0
    for file_name in json_files:
        with open(os.path.join(json_dir, file_name), 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        # JSON에 기록된 이미지 크기 사용 (이미지 파일 안 열어봄)
        img_w = data['imageWidth']
        img_h = data['imageHeight']
        
        yolo_lines = []
        for shape in data['shapes']:
            label = shape['label']
            
            # 오타 교정: ballard -> bollard
            if label == "ballard": label = "bollard"
            
            if label not in classes:
                continue
            
            class_id = classes.index(label)
            points = shape['points']
            
            # Bounding Box 계산
            xs = [p[0] for p in points]
            ys = [p[1] for p in points]
            
            x_min, x_max = min(xs), max(xs)
            y_min, y_max = min(ys), max(ys)
            
            # YOLO 정규화 (중심X, 중심Y, 너비, 높이)
            center_x = ((x_min + x_max) / 2.0) / img_w
            center_y = ((y_min + y_max) / 2.0) / img_h
            width = (x_max - x_min) / img_w
            height = (y_max - y_min) / img_h
            
            yolo_lines.append(f"{class_id} {center_x:.6f} {center_y:.6f} {width:.6f} {height:.6f}")

        # JSON 파일명과 똑같은 이름의 .txt 파일 생성
        txt_name = os.path.splitext(file_name)[0] + '.txt'
        with open(os.path.join(save_dir, txt_name), 'w', encoding='utf-8') as f:
            f.write('\n'.join(yolo_lines))
        count += 1

    print(f"✅ 변환 완료! 총 {count}개의 파일이 '{save_dir}'에 생성되었습니다.")

# --- 설정 구간 ---
my_classes = [
    'bollard', 'kickboard', 'braille_block', 'crosswalk', 
    'traffic_light', 'person', 'vehicle', 'store_entrance'
]

# 실행
convert_labelme_to_yolo_simple(
    json_dir='./dataset/images', # JSON 파일들이 섞여 있는 곳
    save_dir='./dataset/labels', # TXT 결과물이 저장될 곳
    classes=my_classes
)