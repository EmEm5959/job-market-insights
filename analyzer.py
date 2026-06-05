from collections import Counter

def analyze(jobs):
    skill_list = []

    for job in jobs:
        skill_list.extend(job["skills"])

    return Counter(skill_list).most_common()