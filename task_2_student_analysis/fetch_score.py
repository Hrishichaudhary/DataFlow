import requests

def fetch_scores():

    url = "https://datasets-server.huggingface.co/rows?dataset=vunderkind%2Fstudent-engagement-and-performance&config=default&split=train&offset=0&length=50"

    response = requests.get(url,timeout= 30)

    response.raise_for_status()
    # print(response.status_code)

    data = response.json()
    # print(data.keys())


    student_details = data["rows"]

    student_ids = []
    scores = []

    for student in student_details:
        student_data = student.get("row")

        student_id = student_data.get("student_id")
        final_exam_score = student_data.get("final_exam_score")
        
        scores.append(final_exam_score)
        student_ids.append(student_id)

    # average_scores = sum(scores)/len(scores)

    return student_ids, scores

# print(type(student_details))
# print(len(student_details))
# print(student_details[0])
