# (1) Phân tích lỗi
# Toán tử logic bị dùng sai: Hệ thống đang dùng toán tử or.
# Sự khác biệt giữa and và or:
# Toán tử and (VÀ): Chỉ trả về Đúng (True) khi tất cả các điều kiện thành phần đều đúng.
# Toán tử or (HOẶC): Chỉ cần một trong các điều kiện đúng là nó trả về Đúng (True).
# Dò luồng thực thi (Trace code) với donor_age = 16 và donor_weight = 55:

# (2) Sửa lỗi
print("--- BLOOD DONOR SCREENING SYSTEM ---")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra điều kiện hiến máu
if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE.")
    # Nêu rõ lý do không đủ điều kiện
    if donor_age < 18 and donor_weight < 50:
        print("Reason: Underage (under 18) and underweight (under 50kg).")
    elif donor_age < 18:
        print("Reason: Underage (under 18).")
    else:
        print("Reason: Underweight (under 50kg).")




