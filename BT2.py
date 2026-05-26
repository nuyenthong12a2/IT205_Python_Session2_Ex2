""""
if donor_age >= 18 or donor_weight >= 50:
  Quy chuẩn y tế yêu cầu người hiến máu phải thỏa mãn đồng thời cả hai tiêu chí, nhưng toán tử or chỉ cần một trong hai vế đúng là nó đã cho cả biểu thức đúng.
    
"""
print("--- BLOOD DONOR SCREENING SYSTEM ---")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra điều kiện hiến máu (Đã sửa lỗi toán tử thành and)
if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")
    
    # Bổ sung lý do cụ thể để tình nguyện viên biết giải thích cho khách
    print("Reason(s):")
    if donor_age < 18:
        print("- Age must be 18 or older.")
    if donor_weight < 50:
        print("- Weight must be 50 kg or heavier.")