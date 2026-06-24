import os
import json

def fix_json_internal_path(target_dir, prefix="choi_"):
    if not os.path.exists(target_dir):
        print(f"폴더를 찾을 수 없습니다: {target_dir}")
        return

    json_files = [f for f in os.listdir(target_dir) if f.endswith('.json')]
    count = 0

    for file_name in json_files:
        json_path = os.path.join(target_dir, file_name)
        
        try:
            with open(json_path, 'r', encoding='utf-8') as f:
                data = json.load(f)

            # 내부 imagePath가 prefix로 시작하지 않는 경우에만 수정
            if 'imagePath' in data and not data['imagePath'].startswith(prefix):
                # 예: "frame_0000.jpg" -> "choi_frame_0000.jpg"
                data['imagePath'] = prefix + data['imagePath']
                
                with open(json_path, 'w', encoding='utf-8') as f:
                    json.dump(data, f, indent=2, ensure_ascii=False)
                
                count += 1
                print(f"수정 완료: {file_name} 내 경로 업데이트")
            else:
                print(f"건너뜀: {file_name} (이미 수정되었거나 경로 정보 없음)")

        except Exception as e:
            print(f"오류 발생 ({file_name}): {e}")

    print(f"✅ 총 {count}개의 JSON 파일 내부 경로를 수정했습니다. 이제 Labelme에서 열어보세요!")

# 실행 (현재 choi_ 파일들이 있는 폴더 경로를 넣으세요)
target_folder = './dataset2/images' 
fix_json_internal_path(target_folder, "choi_")