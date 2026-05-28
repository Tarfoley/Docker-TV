import urllib.request
import time
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
TARGET_URL = "http://node-web:3000/"

while True:
	try:
		with urllib.request.urlopen(TARGET_URL, timeout=3) as response:
			if response.status == 200:
				logging.info(f"OK - {response.read().decode()}")
	except Exception as e:
		logging.error(f"FAIL - {e}")
	time.sleep(5)

