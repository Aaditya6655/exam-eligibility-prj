from datetime import datetime, timedelta

def check_exam_eligibility():
    print("=== Exam Eligibility Checker ===")
    
    # Get user input
    name = input("Enter your name: ").strip()
    age = int(input("Enter your age: "))
    registration_date_str = input("Enter registration date (YYYY-MM-DD): ").strip()
    exam_date_str = input("Enter exam date (YYYY-MM-DD): ").strip()
    
    try:
        # Parse dates
        registration_date = datetime.strptime(registration_date_str, "%Y-%m-%d").date()
        exam_date = datetime.strptime(exam_date_str, "%Y-%m-%d").date()
        current_date = datetime.now().date()
        
        # Eligibility conditions
        is_age_eligible = age >= 15
        is_registration_valid = (current_date - registration_date) <= timedelta(days=30)
        is_exam_date_valid = exam_date >= current_date
        
        print("\n" + "="*50)
        print(f"ELIGIBILITY REPORT FOR: {name.upper()}")
        print("="*50)
        
        # Check each condition
        print(f"✓ Age Requirement (18+): {'PASS' if is_age_eligible else 'FAIL'} (Age: {age})")
        print(f"✓ Registration Validity (within 30 days): {'PASS' if is_registration_valid else 'FAIL'}")
        print(f"  Registration Date: {registration_date}")
        print(f"  Days since registration: {(current_date - registration_date).days}")
        print(f"✓ Exam Date Validity (future date): {'PASS' if is_exam_date_valid else 'FAIL'}")
        print(f"  Exam Date: {exam_date}")
        
        # Final eligibility
        is_eligible = is_age_eligible and is_registration_valid and is_exam_date_valid
        
        print("\n" + "="*50)
        print(f"FINAL STATUS: {'✅ ELIGIBLE' if is_eligible else '❌ NOT ELIGIBLE'}")
        print("="*50)
        
        if not is_eligible:
            reasons = []
            if not is_age_eligible:
                reasons.append("Age below 18 years")
            if not is_registration_valid:
                reasons.append("Registration expired (more than 30 days)")
            if not is_exam_date_valid:
                reasons.append("Exam date is in the past")
            print("Reasons for ineligibility:")
            for reason in reasons:
                print(f"  • {reason}")
                
    except ValueError as e:
        print("❌ Error: Invalid date format! Please use YYYY-MM-DD (e.g., 2024-12-25)")

# Enhanced version with multiple students
def check_multiple_students():
    while True:
        check_exam_eligibility()
        continue_input = input("\nCheck another student? (y/n): ").strip().lower()
        if continue_input != 'y':
            print("Thank you for using Exam Eligibility Checker!")
            break

# Run the program
if __name__ == "__main__":
    choice = input("Check single student (1) or multiple students (2)? [1/2]: ").strip()
    if choice == '2':
        check_multiple_students()
    else:
        check_exam_eligibility()