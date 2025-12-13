import os
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# 修改成你要監控的資料夾
FOLDER_TO_WATCH = r"修改成你要監控的資料夾路徑"

class ChangeExtensionHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            time.sleep(1)  # 等待檔案寫入完成
            base, ext = os.path.splitext(event.src_path)
            new_path = base + ".png"
            try:
                os.rename(event.src_path, new_path)
                print(f"改名：{event.src_path} ➜ {new_path}")
            except Exception as e:
                print(f"錯誤：{e}")

if __name__ == "__main__":
    print(f"開始監控資料夾：{FOLDER_TO_WATCH}")
    event_handler = ChangeExtensionHandler()
    observer = Observer()
    observer.schedule(event_handler, path=FOLDER_TO_WATCH, recursive=False)
    observer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
