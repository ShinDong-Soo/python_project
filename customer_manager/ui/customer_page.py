# 고객 목록 / 검색 / 상세정보 화면의 준비 단계

import tkinter as tk
from tkinter import ttk

from services.customer_service import CustomerService
from ui.customer_form import CustomerForm


class CustomerPage(tk.Frame):
    def __init__(self, master, customer_service: CustomerService):
        super().__init__(master, bg="white")
        self.customer_service = customer_service
        self.customers = []

        self.create_widgets()
        self.load_customers()

    def create_widgets(self):
        title_label = tk.Label(
            self,
            text="고객 관리",
            font=("맑은 고딕", 18, "bold"),
            bg="white"
        )
        title_label.pack(anchor="w", padx=20, pady=(20, 10))

        body_frame = tk.Frame(self, bg="white")
        body_frame.pack(fill="both", expand=True, padx=20, pady=10)

        left_frame = tk.Frame(body_frame, bg="white", bd=1, relief="solid")
        left_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))

        left_title = tk.Label(
            left_frame,
            text="고객 목록",
            font=("맑은 고딕", 12, "bold"),
            bg="white"
        )
        left_title.pack(anchor="w", padx=10, pady=10)

        search_frame = tk.Frame(left_frame, bg="white")
        search_frame.pack(fill="x", padx=10, pady=5)

        self.search_entry = tk.Entry(search_frame)
        self.search_entry.pack(side="left", fill="x", expand=True, padx=(0, 5))

        search_button = tk.Button(search_frame, text="검색")
        search_button.pack(side="left")

        list_frame = tk.Frame(left_frame, bg="white")
        list_frame.pack(fill="both", expand=True, padx=10, pady=(5, 10))

        self.customer_tree = ttk.Treeview(
            list_frame,
            columns=("name", "phone", "gender", "first_visit_date"),
            show="headings"
        )

        self.customer_tree.heading("name", text="이름")
        self.customer_tree.heading("phone", text="연락처")
        self.customer_tree.heading("gender", text="성별")
        self.customer_tree.heading("first_visit_date", text="첫 방문일")

        self.customer_tree.column("name", width=140, anchor="center")
        self.customer_tree.column("phone", width=180, anchor="center")
        self.customer_tree.column("gender", width=80, anchor="center")
        self.customer_tree.column("first_visit_date", width=140, anchor="center")

        scrollbar = ttk.Scrollbar(
            list_frame,
            orient="vertical",
            command=self.customer_tree.yview
        )
        self.customer_tree.configure(yscrollcommand=scrollbar.set)

        self.customer_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.customer_tree.bind("<<TreeviewSelect>>", self.on_select_customer)

        right_frame = tk.Frame(body_frame, bg="white", bd=1, relief="solid", width=300)
        right_frame.pack(side="right", fill="both")
        right_frame.pack_propagate(False)

        right_title = tk.Label(
            right_frame,
            text="고객 상세 정보",
            font=("맑은 고딕", 12, "bold"),
            bg="white"
        )
        right_title.pack(anchor="w", padx=10, pady=10)

        self.detail_text = tk.Text(
            right_frame,
            font=("맑은 고딕", 11),
            wrap="word",
            state="disabled"
        )
        self.detail_text.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        register_button = tk.Button(
            self,
            text="고객 등록",
            width=12,
            command=self.open_customer_form
        )
        register_button.place(relx=0.98, rely=0.55, anchor="e")

    def open_customer_form(self):
        CustomerForm(
            self,
            self.customer_service,
            on_save_callback=self.load_customers
        )

    def load_customers(self):
        self.customers = self.customer_service.get_all_customers()
        print("page customers count:", len(self.customers))

        for item in self.customer_tree.get_children():
            self.customer_tree.delete(item)

        for customer in self.customers:
            print("insert tree:", customer.name, customer.phone)
            self.customer_tree.insert(
                "",
                "end",
                values=(
                    customer.name,
                    customer.phone,
                    customer.gender,
                    customer.first_visit_date
                )
            )

        self.clear_detail()

    def on_select_customer(self, event):
        selected_items = self.customer_tree.selection()
        if not selected_items:
            return

        selected_item = selected_items[0]
        values = self.customer_tree.item(selected_item, "values")

        selected_name = values[0]
        selected_phone = values[1]

        for customer in self.customers:
            if customer.name == selected_name and customer.phone == selected_phone:
                self.show_customer_detail(customer)
                break

    def show_customer_detail(self, customer):
        detail_message = (
            f"이름: {customer.name}\n"
            f"연락처: {customer.phone}\n"
            f"성별: {customer.gender}\n"
            f"첫 방문일: {customer.first_visit_date}\n"
            f"메모: {customer.note}\n"
            f"주의사항: {customer.caution}\n"
            f"생성일: {customer.created_at}\n"
            f"수정일: {customer.updated_at}\n"
        )

        self.detail_text.config(state="normal")
        self.detail_text.delete("1.0", tk.END)
        self.detail_text.insert("1.0", detail_message)
        self.detail_text.config(state="disabled")

    def clear_detail(self):
        self.detail_text.config(state="normal")
        self.detail_text.delete("1.0", tk.END)
        self.detail_text.insert("1.0", "고객을 선택하면 상세 정보가 표시됩니다.")
        self.detail_text.config(state="disabled")

'''
CustomerPage 생성
 ↓
Frame 생성
 ↓
서비스 저장
 ↓
빈 고객 리스트 생성
 ↓
UI 만들기
 ↓
DB 고객 목록 불러오기
'''

'''
고객 관리
┌──────────── 고객 목록 ────────────┐ ┌── 고객 상세 정보 ──┐
│ 검색창 [        ] [검색]          │ │ 선택한 고객 정보    │
│ 이름 / 연락처 / 성별 / 첫방문일    │ │                    │
│ 고객 테이블(Treeview)             │ │                    │
└──────────────────────────────────┘ └────────────────────┘
                              [고객 등록]
'''