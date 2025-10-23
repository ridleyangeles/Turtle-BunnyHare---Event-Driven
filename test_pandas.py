import pandas as pd
import re

# Sample dataset (palitan mo na lang ng actual CSV/DB)
df = pd.DataFrame({
    "employee_id": [1, 2, 3],
    "task_log": [0, 1, 2],
    "credit_card_number": ["123456789", "****5678", "9876****"],
    "refund_method": ["card", "paypal", "card"],
    "payment_method": ["card", "paypal", "paypal"],
    "grade": [None, 85, 90],
    "grade_status": ["final", "pending", "final"],
    "event_type": ["public", "private", "public"],
    "sponsor_name": [None, "Company A", None],
    "order_id": [101, 102, 103],
    "email_confirmed": [False, True, False],
    "update_time": [None, pd.Timestamp("2025-01-01"), None],
    "update_version": [None, "v1.2", "v1.0"],
    "purchase_id": [None, 20, 30],
    "shift_date": [pd.Timestamp("2025-01-01"), None, pd.Timestamp("2025-01-02")],
    "class_size": [60, 30, 70],
    "assistant_id": [None, None, 5],
    "checkin_time": [pd.Timestamp("2025-01-01 10:00"),
                     pd.Timestamp("2025-01-01 10:00"),
                     pd.Timestamp("2025-01-01 10:00")],
    "checkout_time": [pd.Timestamp("2025-01-02 12:00"),
                      pd.Timestamp("2025-01-01 13:00"),
                      pd.Timestamp("2025-01-01 14:00")],
    "technician_id": [None, 5, None],
    "hire_date": [pd.Timestamp("2025-01-01"), pd.Timestamp("2025-01-01"), pd.Timestamp("2025-01-01")],
    "clearance_submitted": [None, pd.Timestamp("2025-01-08"), None],
    "contract_start": [pd.Timestamp("2025-01-01"), pd.Timestamp("2025-01-01"), pd.Timestamp("2025-01-01")],
    "contract_end": [pd.Timestamp("2027-01-01"), pd.Timestamp("2026-01-01"), pd.Timestamp("2025-06-01")],
    "job_title": ["Manager", "Unlisted", "Engineer"],
    "donation_amount": [2000, 500, 1200],
    "public_thanks_flag": [False, True, False],
    "milestone_date": [None, pd.Timestamp("2025-02-01"), pd.Timestamp("2025-03-01")],
    "teacher_id": [1, 2, 3],
    "student_id": [1, 2, 3],
    "relationship": ["child", "none", "cousin"],
    "file_size": [5*1024*1024, 12*1024*1024, 8*1024*1024],
    "payment_date": [pd.Timestamp("2025-01-10"), pd.Timestamp("2025-01-01"), pd.Timestamp("2025-01-15")],
    "due_date": [pd.Timestamp("2025-01-05"), pd.Timestamp("2025-01-01"), pd.Timestamp("2025-01-10")],
    "late_fee_applied": [False, False, True],
    "age": [4, 7, 5],
    "level": ["Grade 1", "Kinder", "Kinder"],
    "transaction_date": [pd.Timestamp("2026-01-01"), pd.Timestamp("2025-01-01"), pd.Timestamp("2025-01-01")],
    "project_code": ["P001", "P001", "P003"],
    "appointment_date": [pd.Timestamp("2024-12-31"), pd.Timestamp("2025-01-06"), pd.Timestamp("2025-01-11")],
    "registration_date": [pd.Timestamp("2025-01-01"), pd.Timestamp("2025-01-05"), pd.Timestamp("2025-01-10")],
    "purchase_quantity": [0, 5, 10],
    "hours_worked": [13, 8, 11],
    "child_id": [None, 4, None],
    "reservation_date": [pd.Timestamp("2025-12-01"), pd.Timestamp("2024-12-01"), pd.Timestamp("2025-05-01")],
    "order_quantity": [5.5, 3, 7],
    "department_id": [None, 20, None],
    "complaint_text": ["short", "This is valid complaint", ""],
    "survey_status": ["incomplete", "complete", "complete"],
    "evaluation_flag": [True, False, True],
    "terms_agreed": [False, True, True],
    "country": ["PH", "US", "PH"],
    "passport_number": [None, "AB12345", None],
    "review_score": [0, 3, 5],
    "guest_age": [17, 19, 16],
    "is_accompanied": [False, True, True],
    "email": ["user@domain", "invalidemail", "test@gmail.com"],
    "file_type": ["jpg", "txt", "png"],
    "absence_count": [6, 2, 4],
    "resume_file": [None, "resume.pdf", "cv.doc"],
    "availability": ["Available", "Unavailable", "Available"],
    "stock": [0, 5, 10],
    "request_date": [pd.Timestamp("2025-01-05"), pd.Timestamp("2025-01-10"), pd.Timestamp("2025-01-15")],
    "leave_start": [pd.Timestamp("2025-01-04"), pd.Timestamp("2025-01-08"), pd.Timestamp("2025-01-12")],
    "event_date": [pd.Timestamp("2025-01-04"), pd.Timestamp("2025-01-06"), pd.Timestamp("2025-01-03")],
    "admin_approval": [False, True, False],
    "citizen_type": ["Adult", "Senior", "Adult"],
    "promo_code": ["PROMO-123", "DISCOUNT50", "PROMO-789"],
    "verified": [True, True, False],
    "profile_picture": [None, "pic.jpg", None],
    "final_grade": [50, 90, 59],
    "tutorial_flag": [False, True, False],
    "duration_hours": [3, 1, 2],
    "invoice_total": [90, 200, 300],
    "line_item_total": [100, 200, 300],
    "status": ["inactive", "active", "inactive"],
    "post_count": [1, 5, 0],
    "shift_start": [pd.to_datetime("21:00:00").time(),
                    pd.to_datetime("09:00:00").time(),
                    pd.to_datetime("22:30:00").time()],
    "shift_type": ["night", "day", "night"],
    "document_id": ["DOC123", "DOC456", "DOC789"],
    "document_name": ["DOC123_Report.pdf", "WrongName.pdf", "DOC789.docx"],
    "encryption_flag": [False, True, False],
    "balance": [0, 500, -50],
    "account_status": ["open", "closed", "open"],
    "subject_enrolled": [1, 2, 3],
    "application_date": [None, pd.Timestamp("2025-01-01"), pd.Timestamp("2025-01-02")],
    "leave_balance": [5, -2, 0],
    "school_id": [None, "ID123", None],
    "manual_entry_flag": [False, False, True]
})

approved_jobs = ["Manager", "Engineer", "Staff"]
violations = {}

# ==== RULES 1–60 ====
violations["Rule 1"] = df[df['task_log'] < 1]
violations["Rule 2"] = df[df['credit_card_number'].str.contains(r'\d{4,}', na=False)]
violations["Rule 3"] = df[df['refund_method'] != df['payment_method']]
violations["Rule 4"] = df[df['grade'].isna() & (df['grade_status'] == "final")]
violations["Rule 5"] = df[(df['event_type'] == "public") & (df['sponsor_name'].isna())]

# FIXED Rule 6
violations["Rule 6"] = df[(df['order_id'].notna()) & (df['email_confirmed'] == False)]

# FIXED Rule 7
violations["Rule 7"] = df[df['update_time'].isna() | df['update_version'].isna()]

violations["Rule 8"] = df[df['purchase_id'].isna()]
violations["Rule 9"] = df[df['shift_date'].isna()]
violations["Rule 10"] = df[(df['class_size'] > 50) & df['assistant_id'].isna()]
violations["Rule 11"] = df[(df['checkout_time'] - df['checkin_time']) > pd.Timedelta(hours=24)]
violations["Rule 12"] = df[df['technician_id'].isna()]
violations["Rule 13"] = df[((pd.Timestamp.now() - df['hire_date']) > pd.Timedelta(days=10)) & df['clearance_submitted'].isna()]
violations["Rule 14"] = df[df['contract_start'].isna() | df['contract_end'].isna()]
violations["Rule 15"] = df[~df['job_title'].isin(approved_jobs)]
violations["Rule 16"] = df[(df['donation_amount'] > 1000) & (df['public_thanks_flag'] == False)]
violations["Rule 17"] = df[df['milestone_date'].isna()]
violations["Rule 18"] = df[(df['teacher_id'] == df['student_id']) & (df['relationship'] == 'parent')]
violations["Rule 19"] = df[df['file_size'] >= 10*1024*1024]
violations["Rule 20"] = df[(df['payment_date'] > df['due_date']) & (df['late_fee_applied'] == False)]
violations["Rule 21"] = df[(df['age'] <= 5) & (df['level'] != 'Kinder')]
violations["Rule 22"] = df[df['transaction_date'] > pd.Timestamp.now()]
violations["Rule 23"] = df[df.duplicated(subset=['project_code'], keep=False)]
violations["Rule 24"] = df[df['appointment_date'] < df['registration_date']]
violations["Rule 25"] = df[df['purchase_quantity'] <= 0]
violations["Rule 26"] = df[df['hours_worked'] > 12]
violations["Rule 27"] = df[df['child_id'].isna()]
violations["Rule 28"] = df[df['reservation_date'].dt.year != pd.Timestamp.now().year]
violations["Rule 29"] = df[(df['contract_end'] - df['contract_start']) > pd.Timedelta(days=730)]
violations["Rule 30"] = df[df['order_quantity'] % 1 != 0]
violations["Rule 31"] = df[df['department_id'].isna()]
violations["Rule 32"] = df[df['complaint_text'].str.len() < 10]
violations["Rule 33"] = df[(df['survey_status'] != 'complete') & (df['evaluation_flag'] == True)]
violations["Rule 34"] = df[df['terms_agreed'] == False]
violations["Rule 35"] = df[(df['country'] != 'local') & df['passport_number'].isna()]
violations["Rule 36"] = df[df['review_score'] == 0]
violations["Rule 37"] = df[(df['guest_age'] < 18) & (df['is_accompanied'] == False)]

# FIXED Rule 38 (stronger email validation)
violations["Rule 38"] = df[~df['email'].astype(str).str.match(r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$', na=False)]

violations["Rule 39"] = df[~df['file_type'].isin(['JPG', 'PNG', 'jpg', 'png'])]
violations["Rule 40"] = df[df['absence_count'] > 5]
violations["Rule 41"] = df[df['resume_file'].isna()]
violations["Rule 42"] = df[(df['availability'] == 'Available') & (df['stock'] < 1)]

# FIXED Rule 43 (correct inequality)
violations["Rule 43"] = df[df['request_date'] < df['leave_start']]

violations["Rule 44"] = df[(df['event_date'].dt.dayofweek >= 5) & (df['admin_approval'] == False)]
violations["Rule 45"] = df[(df['age'] > 60) & (df['citizen_type'] != 'Senior')]
violations["Rule 46"] = df[~df['promo_code'].str.startswith('PROMO-', na=False)]
violations["Rule 47"] = df[(df['verified'] == True) & df['profile_picture'].isna()]
violations["Rule 48"] = df[(df['final_grade'] < 60) & (df['tutorial_flag'] == False)]
violations["Rule 49"] = df[df['duration_hours'] > 2]
violations["Rule 50"] = df[df['hours_worked'] > 10]
violations["Rule 51"] = df[df['invoice_total'] != df['line_item_total']]
violations["Rule 52"] = df[(df['status'] == 'inactive') & (df['post_count'] > 0)]
violations["Rule 53"] = df[(df['shift_type'] == 'night') & (df['shift_start'] < pd.Timestamp('22:00:00').time())]

# FIXED Rule 54 (exact match on doc_id + extension)
allowed_ext = (".pdf", ".docx", ".xlsx")
violations["Rule 54"] = df[~df.apply(lambda x: any(x['document_name'] == f"{x['document_id']}{ext}" for ext in allowed_ext), axis=1)]

violations["Rule 55"] = df[df['encryption_flag'] == False]
violations["Rule 56"] = df[(df['balance'] == 0) & (df['account_status'] != 'closed')]
violations["Rule 57"] = df[(df['subject_enrolled'].notna()) & df['grade'].isna()]
violations["Rule 58"] = df[df['application_date'].isna()]
violations["Rule 59"] = df[df['leave_balance'] < 0]
violations["Rule 60"] = df[df['school_id'].isna() & (df['manual_entry_flag'] == False)]

# ==== PRINT RESULTS ====
for rule, rows in violations.items():
    print(f"\n=== {rule} ===")
    if rows.empty:
        print("✅ No violations found")
    else:
        print(rows)
