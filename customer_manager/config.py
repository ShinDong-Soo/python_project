# 앱 전체에서 공통으로 사용하는 설정값들을 저장

import os

# 핵심
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

APP_TITLE = "고객관리 프로그램"
WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 700

DB_PATH = os.path.join(BASE_DIR, "data", "customer_manager.db")