import os

# 1. 보도블록 라벨 파일들이 들어있는 폴더 경로를 입력하세요.
label_path = './block/valid/labels' 

def change_label_index(path):
    files = [f for f in os.listdir(path) if f.endswith('.txt')]
    
    for filename in files:
        file_full_path = os.path.join(path, filename)
        
        with open(file_full_path, 'r') as f:
            lines = f.readlines()
        
        with open(file_full_path, 'w') as f:
            for line in lines:
                # 줄이 비어있지 않은지 확인
                if line.strip():
                    # 맨 앞의 숫자(0)를 '2'로 바꾸고 나머지는 그대로 유지
                    new_line = '2' + line[1:]
                    f.write(new_line)
                    
    print(f"{len(files)}개의 파일 수정이 완료되었습니다.")

change_label_index(label_path)