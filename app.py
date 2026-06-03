import time
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class DetectiveHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return
        print(f"File created: {event.src_path} at {datetime.now()}")

    def on_modified(self, event):
        if event.is_directory:
            return
        print(f"File modified: {event.src_path} at {datetime.now()}")

    def on_deleted(self, event):
        if event.is_directory:
            return
        print(f"File deleted: {event.src_path} at {datetime.now()}")

if __name__ == "__main__":
    path = "./files"  # Monitor the current directory
    event_handler = DetectiveHandler()
    observer = Observer()
    observer.schedule(event_handler, path, recursive=True)
    observer.start()
    print(f"Monitoring {path} for file changes...")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()