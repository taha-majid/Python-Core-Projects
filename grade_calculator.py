# =================================================================
# Project: German Grade & Performance Calculator
# Author: Taha Mahmoud
# Description: Standardized script to analyze educational scores
# =================================================================

def calculate_average(grades):
    """Calculates the mathematical average of a given list of scores."""
    if not grades:
        return 0
    return sum(grades) / len(grades)

def get_german_grade_label(average):
    """Maps numerical averages to official German academic standards."""
    if average >= 90: 
        return "1.0 (Sehr Gut)"
    elif average >= 80: 
        return "2.0 (Gut)"
    elif average >= 70: 
        return "3.0 (Befriedigend)"
    elif average >= 50: 
        return "4.0 (Ausreichend)"
    else: 
        return "5.0 (Nicht Bestanden)"

def main():
    print("=========================================")
    print("      GERMAN PERFORMANCE ANALYZER        ")
    print("=========================================")
    
    # Mock data representing rigorous testing profiles
    student_scores = [88, 94, 76, 82, 91]
    
    final_avg = calculate_average(student_scores)
    grade_label = get_german_grade_label(final_avg)
    
    print(f" Analyzed Components: {len(student_scores)} Core Modules")
    print(f" Calculated Average : {final_avg:.2f}%")
    print(f" Academic Standing  : {grade_label}")
    print("=========================================")

if __name__ == "__main__":
    main()
