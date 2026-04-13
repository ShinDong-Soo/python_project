# 프로그램 전체를 조립하고 실행하는 총괄 관리자

from database.db_manager import DBManager
from database.customer_repository import CustomerRepository
from services.customer_service import CustomerService
from ui.main_window import MainWindow

class App:
    def __init__(self):
        self.db_manager = DBManager()
        self.main_window = None

    # 핵심
    def setup(self):
        '''프로그램 시작 전에 필요한 초기 작업 수행'''
        self.db_manager.initialize_database()

        customer_repository = CustomerRepository(self.db_manager)
        customer_service = CustomerService(customer_repository)

        self.main_window = MainWindow(customer_service)

    def run(self):
        self.setup()
        self.main_window.run()


'''
App 시작
 ↓
DB 생성
 ↓
Repository 생성
 ↓
Service 생성
 ↓
UI 생성
 ↓
프로그램 실행
'''