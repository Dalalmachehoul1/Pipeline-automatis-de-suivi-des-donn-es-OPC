
import logging
import time
from pathlib import Path
from threading import Lock

from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer

from src.config import RAW_DIR
from src.pipeline import main as run_pipeline


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("logs/automation.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)

logger = logging.getLogger(__name__)
pipeline_lock = Lock()


def wait_until_file_is_ready(file_path: Path, timeout: int = 60) -> bool:
    """Attend que le fichier Excel soit entièrement copié."""
    start = time.time()
    previous_size = -1
    stable_checks = 0

    while time.time() - start < timeout:
        if not file_path.exists():
            return False

        try:
            current_size = file_path.stat().st_size

            if current_size > 0 and current_size == previous_size:
                stable_checks += 1
                if stable_checks >= 3:
                    return True
            else:
                stable_checks = 0

            previous_size = current_size

        except OSError:
            stable_checks = 0

        time.sleep(2)

    return False


def trigger_pipeline(file_path: Path):
    if file_path.suffix.lower() != ".xlsx":
        return

    if file_path.name.startswith("~$"):
        return

    if not file_path.is_relative_to(RAW_DIR):
        return

    if not wait_until_file_is_ready(file_path):
        logger.error("Fichier indisponible ou copie incomplète : %s", file_path)
        return

    with pipeline_lock:
        logger.info("Nouveau rapport détecté : %s", file_path)

        try:
            run_pipeline()
            logger.info("Pipeline exécuté avec succès.")
        except Exception:
            logger.exception("Erreur pendant l'exécution du pipeline.")


class ExcelHandler(FileSystemEventHandler):

    def on_created(self, event):
        if not event.is_directory:
            trigger_pipeline(Path(event.src_path))

    def on_modified(self, event):
        if not event.is_directory:
            trigger_pipeline(Path(event.src_path))

    def on_moved(self, event):
        if not event.is_directory:
            trigger_pipeline(Path(event.dest_path))

def start_watcher():
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    observer = Observer()
    observer.schedule(
        ExcelHandler(),
        str(RAW_DIR),
        recursive=True,
    )

    observer.start()

    logger.info("Surveillance automatique démarrée : %s", RAW_DIR)

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        logger.info("Arrêt de la surveillance.")
        observer.stop()

    observer.join()


if __name__ == "__main__":
    start_watcher()
