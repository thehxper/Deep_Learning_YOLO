import os
from collections import Counter

# 1. 라벨 파일이 들어있는 폴더 경로 (본인 환경에 맞게 수정)
label_dir = './dataset/train/labels'

# 2. 클래스 이름 정의 (data.yaml과 동일하게)
class_names = {0: 'bollard', 1: 'crosswalk', 2: 'braille block'}

def count_classes(path):
    all_counts = Counter()
    file_list = [f for f in os.listdir(path) if f.endswith('.txt')]
    
    for filename in file_list:
        with open(os.path.join(path, filename), 'r') as f:
            lines = f.readlines()
            for line in lines:
                if line.strip():
                    class_id = int(line.split()[0])
                    all_counts[class_id] += 1
                    
    print("-" * 30)
    print(f"{'Class ID':<10} | {'Name':<12} | {'Count':<8}")
    print("-" * 30)
    
    # ID 순서대로 출력
    for cid in sorted(all_counts.keys()):
        name = class_names.get(cid, "Unknown")
        print(f"{cid:<10} | {name:<12} | {all_counts[cid]:<8}")
    
    print("-" * 30)
    print(f"총 라벨 파일 수: {len(file_list)}개")
    print(f"총 검출 객체 수: {sum(all_counts.values())}개")

if __name__ == "__main__":
    count_classes(label_dir)