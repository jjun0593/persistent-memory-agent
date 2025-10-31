from chat_memory import create_table, add_message, get_all_messages
from restore_from_backup import restore_from_backup
import os
import time

# 1️⃣ DB 테이블 준비
create_table()

# 2️⃣ 메시지 추가
add_message("user", "이거 복구 테스트야!")
add_message("assistant", "좋아, 완벽하게 작동하네 😎")

time.sleep(1)  # DB 작업 안정화 대기

# 3️⃣ DB 삭제 (복구 테스트용)
if os.path.exists("chat_memory.db"):
    try:
        os.remove("chat_memory.db")
        print("💀 chat_memory.db deleted manually!")
    except PermissionError:
        print("⚠️ 파일이 아직 사용 중입니다. 잠시 후 다시 시도하세요.")

time.sleep(1)

# 4️⃣ 백업 복구 실행
restore_from_backup()

# 5️⃣ 복구된 데이터 출력
print("\n💬 Restored chat history:")
for sender, msg, t in get_all_messages():
    print(f"[{t}] {sender}: {msg}")
