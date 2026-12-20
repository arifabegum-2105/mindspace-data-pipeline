import subprocess
import sys
import logging
from datetime import datetime

logging.basicConfig(
    filename="pipeline.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

STEPS = ["generate_data.py", "clean_data.py", "load_db.py",
         "merge_live.py", "transform.py", "quality_checks.py"]


logging.info("Pipeline started")
for step in STEPS:
    result = subprocess.run([sys.executable, step], capture_output=True, text=True)
    if result.returncode != 0:
        logging.error(f"{step} FAILED: {result.stderr}")
        print(f"Failed at {step}. Check pipeline.log")
        sys.exit(1)
    logging.info(f"{step} OK")

logging.info("Pipeline finished")
print("Pipeline finished", datetime.now())