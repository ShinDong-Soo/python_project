# 사용자가 실제로 보는 앱의 전체 틀(창, 헤더, 본문 레이아웃) 을 만드는 코드

import tkinter as tk

from config import APP_TITLE, WINDOW_WIDTH, WINDOW_HEIGHT
from ui.customer_page import CustomerPage
from services.customer_service import CustomerService

class MainWindow:
    def __init__(self, customer_service: CustomerService):
        self.customer_service = customer_service

        self.root = tk.Tk()
        self.root.title(APP_TITLE)
        self.root.geometry(f'{WINDOW_WIDTH}x{WINDOW_HEIGHT}')

        self.create_layout()

    # 핵심
    def create_layout(self):
        self.root.configure(bg='#f5f5f5')

        header = tk.Frame(self.root, height=60, bg='#dddddd')
        header.pack(side='top', fill='x')

        title_label = tk.Label(
            header,
            text = APP_TITLE,
            font = ('맑은 고딕', 16, 'bold'),
            bg='#dddddd'
        )
        title_label.pack(side='left', padx=20, pady=15)

        content_frame = tk.Frame(self.root, bg='white')
        content_frame.pack(fill='both', expand=True, padx=10, pady=10)

        customer_page = CustomerPage(content_frame, self.customer_service)
        customer_page.pack(fill='both', expand=True)

    def run(self):
        self.root.mainloop()

'''
MainWindow
 ├─ Tk 메인 창 생성
 ├─ 상단 헤더 생성
 │   └─ 제목 라벨
 ├─ 본문 영역 생성
 │   └─ CustomerPage 삽입
 └─ mainloop 실행
'''
'''
┌───────────────────────────── root(MainWindow) ─────────────────────────────┐
│  고객관리 프로그램  ← header + title_label                                  │
├────────────────────────────────────────────────────────────────────────────┤
│                                                                            │
│   고객 관리                                                                 │
│   ┌──────────────────── customer_page ───────────────────┐                 │
│   │ 고객 목록                │ 고객 상세 정보              │                 │
│   │ 검색창 + 테이블          │ 상세 텍스트 + 등록버튼       │                 │
│   └──────────────────────────────────────────────────────┘                 │
│                                                                            │
│                 ↑ 이 전체 흰색 영역 = content_frame                         │
└────────────────────────────────────────────────────────────────────────────┘
'''
