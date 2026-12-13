from fetch_score import fetch_scores
from visualization import visualize_scores
import requests


def main():
    
    try:
        student_ids, scores = fetch_scores()
        
        if len(student_ids) == 0 or len(scores) == 0:
            print("No student record found")
        else:

            visualize_scores(student_ids, scores)
  
        
    except requests.exceptions.RequestException as error:
        print(f"API error: {error}")
    


if __name__ == "__main__":
    main()