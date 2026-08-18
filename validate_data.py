import json


#  LOAD JSON FILES


try:
    with open("course.json", "r", encoding="utf-8") as file:
        courses = json.load(file)

    with open("university.json", "r", encoding="utf-8") as file:
        university = json.load(file)

except FileNotFoundError as e:
    print("File not found:", e)
    exit()

except json.JSONDecodeError as e:
    print("Invalid JSON:", e)
    exit()


# GET COURSE RECORD


if isinstance(courses, list):

    if len(courses) == 0:
        print("course.json is empty")
        exit()

    course = courses[0]

else:
    course = courses



#  COURSE DATA VALIDATION


print("\n================================")
print("COURSE DATA VALIDATION")
print("================================")


required_course_fields = [
    "courseName",
    "universityName",
    "campusName",
    "courseLevel",
    "courseSubDiscipline",
    "courseTaughtLanguages",
    "attendanceType",
    "duration",
    "durationInMonths",
    "firstYearTuitionFees",
    "courseURL",
    "entry_requirements",
    "courseDescription",
    "careerOpportunities",
    "sourceUrl",
    "lastVerifiedDate"
]


for field in required_course_fields:

    if field in course and course[field] not in [None, "", []]:

        print(f"{field}: OK")

    else:

        print(f"{field}: MISSING")

#  UNIVERSITY DATA VALIDATION


print("\n================================")
print("UNIVERSITY DATA VALIDATION")
print("================================")


required_university_fields = [
    "universityName",
    "universityWebsite",
    "universityInfo",
    "countryName",
    "cityName",
    "courseLevel",
    "sourceUrl",
    "lastVerifiedDate"
]


for field in required_university_fields:

    if field in university and university[field] not in [None, "", []]:

        print(f"{field}: OK")

    else:

        print(f"{field}: MISSING")


#  TUITION FEE VALIDATION


print("\n================================")
print("VALUE VALIDATION")
print("================================")


fee_data = course.get("firstYearTuitionFees")


if fee_data:

    currency = fee_data.get("currency")
    amount = fee_data.get("amount")

    if currency == "AED":

        print("Tuition currency: VALID")

    else:

        print("Tuition currency: INVALID")


    if isinstance(amount, (int, float)) and amount > 0:

        print("Tuition fee: VALID")

    else:

        print("Tuition fee: INVALID")

else:

    print("Tuition fee: MISSING")


#  DURATION VALIDATION

duration = course.get("duration")

duration_months = course.get("durationInMonths")


if duration:

    print("Duration: VALID")

else:

    print("Duration: MISSING")


if isinstance(duration_months, int) and duration_months > 0:

    print("Duration in months: VALID")

else:

    print("Duration in months: INVALID")


#  COURSE URL VALIDATION


course_url = course.get("courseURL")


if course_url and course_url.startswith("http"):

    print("Course URL: VALID")

else:

    print("Course URL: INVALID")
# UNIVERSITY URL VALIDATION

university_url = university.get("universityWebsite")
if university_url and university_url.startswith("http"):

    print("University URL: VALID")

else:

    print("University URL: INVALID")

# SOURCE URL VALIDATION

course_source = course.get("sourceUrl")

university_source = university.get("sourceUrl")

if course_source and course_source.startswith("http"):
     print("Course source URL: VALID")
else:
    print("Course source URL: INVALID")
if university_source and university_source.startswith("http"):
    print("University source URL: VALID")
else:
    print("University source URL: INVALID")
# INTAKE VALIDATION
intakes = course.get("intakeYears")
if isinstance(intakes, list) and len(intakes) > 0:

    print("Course intake: VALID")
else:
    print("Course intake: MISSING")
#  LANGUAGE VALIDATION
languages = course.get("courseTaughtLanguages")
if isinstance(languages, list) and len(languages) > 0:

    print("Course language: VALID")
else:
    print("Course language: MISSING")

#  UNIVERSITY RANKING
qs_ranking = university.get("qsRanking")
if isinstance(qs_ranking, int) and qs_ranking > 0:
    print("QS Ranking: VALID")
else:
     print("QS Ranking: NOT AVAILABLE")
#FINAL RESULT
print("\n================================")
print("VALIDATION COMPLETED")
print("================================")

print("\nCourse:")
print(course.get("courseName"))

print("\nUniversity:")
print(university.get("universityName"))

print("\nTuition Fee:")
print(course.get("firstYearTuitionFees"))

print("\nDuration:")
print(course.get("duration"))

print("\nQS Ranking:")
print(university.get("qsRanking"))

print("\n================================")
print("ALL FILES CHECKED SUCCESSFULLY")
print("================================")

