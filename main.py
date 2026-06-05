from data import jobs
from analyzer import analyze

results = analyze(jobs)

print("\nMost in-demand skills:\n")

for skill, count in results:
    print(f"{skill}: {count}")