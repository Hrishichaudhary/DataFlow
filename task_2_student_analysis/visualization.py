import matplotlib.pyplot as plt

def visualize_scores(student_ids, scores):

    # Calculate average score
    
    average_score = sum(scores)/len(scores)

    # Print average score
    print("Average score:", average_score)

    plt.figure(figsize=(14, 6))

    plt.bar(student_ids, scores)

    plt.xlabel("Student ID")
    plt.ylabel("Exam Score")
    plt.title("Students' Final Exam Scores")
    plt.axhline(y= average_score, color="red", linestyle="--", label="Average")
    plt.legend()
    plt.tight_layout()
    plt.savefig("student_scores.png", dpi=300)

    plt.show()