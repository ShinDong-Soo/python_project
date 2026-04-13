import tkinter as tk
from tkinter import messagebox

from services.customer_service import CustomerService

class CustomerForm(tk.Toplevel):
    def __init__(self, master, customer_service: CustomerService, 
                 on_save_callback=None):
        super().__init__(master)
        self.customer_service = customer_service
        self.on_save_callback = on_save_callback

        self.title('고객 등록')
        self.geometry('420x420')
        self.resizable(False, False)

        self.create_widgets()
    
    def create_widgets(self):
        container = tk.Frame(self, padx=20, pady=20)
        container.pack(fill='both', expand=True)

        title_label = tk.Label(
            container,
            text = '고객 등록',
            font = ('맑은 고딕', 16, 'bold')
        )
        title_label.grid(row=0, column=0, columnspan=2, sticky='w',
                         pady=(0, 20))

        tk.Label(container, text="이름").grid(row=1, column=0, sticky="w", pady=5)
        self.name_entry = tk.Entry(container, width=30)
        self.name_entry.grid(row=1, column=1, sticky="w", pady=5)

        tk.Label(container, text="연락처").grid(row=2, column=0, sticky="w", pady=5)
        self.phone_entry = tk.Entry(container, width=30)
        self.phone_entry.grid(row=2, column=1, sticky="w", pady=5)

        tk.Label(container, text="성별").grid(row=3, column=0, sticky="w", pady=5)
        self.gender_entry = tk.Entry(container, width=30)
        self.gender_entry.grid(row=3, column=1, sticky="w", pady=5)

        tk.Label(container, text="첫 방문일").grid(row=4, column=0, sticky="w", pady=5)
        self.first_visit_entry = tk.Entry(container, width=30)
        self.first_visit_entry.grid(row=4, column=1, sticky="w", pady=5)

        tk.Label(container, text="메모").grid(row=5, column=0, sticky="nw", pady=5)
        self.note_text = tk.Text(container, width=22, height=4)
        self.note_text.grid(row=5, column=1, sticky="w", pady=5)

        tk.Label(container, text="주의사항").grid(row=6, column=0, sticky="nw", pady=5)
        self.caution_text = tk.Text(container, width=22, height=4)
        self.caution_text.grid(row=6, column=1, sticky="w", pady=5)

        button_frame = tk.Frame(container)
        button_frame.grid(row=7, column=0, columnspan=2, pady=20)

        save_button =tk.Button(
            button_frame,
            text = '저장',
            width = 10,
            command = self.save_customer
        )
        save_button.pack(side='left', padx=5)

        cancel_button = tk.Button(
            button_frame,
            text = '취소',
            width = 10,
            command = self.destroy
        )
        cancel_button.pack(side='left', padx=5)

    def save_customer(self):
        name = self.name_entry.get()
        phone = self.phone_entry.get()
        gender = self.gender_entry.get()
        first_visit_date = self.first_visit_entry.get()
        note = self.note_text.get('1.0', tk.END)
        caution = self.caution_text.get('1.0', tk.END)

        success, message = self.customer_service.create_customer(
            name = name,
            phone = phone,
            gender = gender,
            first_visit_date = first_visit_date,
            note = note,
            caution = caution
        )

        if success:
            messagebox.showinfo('저장 완료', message)

            if self.on_save_callback:
                self.on_save_callback()
                
            self.destroy()
        else:
            messagebox.showerror('입력 오류', message)