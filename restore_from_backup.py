import os 
import shutil
import time

DB_FILE = "chat_memory.db"
BACKUP_FILE = DB_FILE + ".bak"

def restore_from_backup():
    if not os.path.exists(BACKUP_FILE):
        print("❌  No backup file found")
        return
    #기존 db 삭제 시도
    if os.path.exists(DB_FILE):
        try: 
            os.remove(DB_FILE)
            print("💀 Old DB deleted.")
        except PermissionError:
            print("⚠️ Database file is locked. Retrying in 1 second...")
            time.sleep(1)
            try: 
                os.remove(DB_FILE)
                print("💀 Old DB deleted on retry.")
            except PermissionError:
                print("⚠️ Still locked. Overwriting instead of deleting...")
                try:
                    shutil.copy(BACKUP_FILE, DB_FILE)
                    print("✅ Database overwritten successfully.")
                    return
                except PermissionError:
                    print("❌ Still locked. Please close Python and retry.")
                    return
    
    shutil.copy(BACKUP_FILE, DB_FILE)
    print(f"✅ Database restored from {BACKUP_FILE}")