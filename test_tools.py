
from career_tools import course_schedule, define_term, study_hours

print(course_schedule.invoke({"course_name": "python"}))

print(define_term.invoke({"term": "agent"}))

print(study_hours.invoke({
    "hours_per_day": 2,
    "days": 5
}))
