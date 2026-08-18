import requests
from bs4 import BeautifulSoup
import re


# =========================================================
# 1. URL
# =========================================================

url = "https://www.birmingham.ac.uk/dubai/study/postgraduate/subjects/engineering-courses/advanced-engineering-management-msc?location=India"


# =========================================================
# 2. REQUEST
# =========================================================

headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    response = requests.get(
        url,
        headers=headers,
        timeout=20
    )

    print("Status code:", response.status_code)

    response.raise_for_status()

except requests.RequestException as e:
    print("Request failed:", e)
    exit()


# =========================================================
# 3. BEAUTIFULSOUP
# =========================================================

soup = BeautifulSoup(
    response.text,
    "html.parser"
)


# =========================================================
# 4. COURSE NAME
# =========================================================

h1 = soup.find("h1")

if h1:
    course_name = h1.get_text(" ", strip=True)
else:
    course_name = None


# =========================================================
# 5. SECTION EXTRACTION
# =========================================================

def get_section_text(section_name):

    heading = soup.find(
        ["h2", "h3"],
        string=lambda text: (
            text and section_name.lower() in text.lower()
        )
    )

    if not heading:
        return None

    texts = []

    for element in heading.find_all_next():

        # Stop at next major section
        if element.name == "h2" and element != heading:
            break

        if element.name in ["p", "li"]:

            text = element.get_text(
                " ",
                strip=True
            )

            if text and text not in texts:
                texts.append(text)

    if texts:
        return " ".join(texts)

    return None


# =========================================================
# 6. TEXT CLEANING
# =========================================================

def clean_text(text):

    if not text:
        return None

    # Remove excessive whitespace
    text = re.sub(r"\s+", " ", text)

    # Fix lowercase-uppercase words joined together
    text = re.sub(
        r"([a-z])([A-Z])",
        r"\1 \2",
        text
    )

    # Fix common words joined by HTML formatting
    replacements = {
        "innovativeproblem": "innovative problem",
        "Thiscourse": "This course",
        "Teachingis": "Teaching is",
        "managementconcepts": "management concepts",
        "managementinformation": "management information",
        "one-to-onewith": "one-to-one with",
        "friendlystudents": "friendly students",
        "UniversityofBirmingham": "University of Birmingham",
        "Dubai,our": "Dubai, our",
        "helpguide": "help guide",
        "aswe": "as we",
        "wecan": "we can",
        "bestandbrightest": "best and brightest",
        "industriesincluding": "industries including",
        "researchproject": "research project",
        "fulltime": "full time",
        "parttime": "part time",
        "yearof": "year of"
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    return text.strip()


# =========================================================
# 7. EXTRACT + CLEAN SECTIONS
# =========================================================

course_overview = clean_text(
    get_section_text("Course overview")
)

course_structure = clean_text(
    get_section_text("Course structure")
)

why_study = clean_text(
    get_section_text(
        "Why study Advanced Engineering Management in Dubai"
    )
)

course_delivery = clean_text(
    get_section_text("Course delivery")
)

module_information = clean_text(
    get_section_text("Module information")
)

entry_requirements = clean_text(
    get_section_text("Entry requirements")
)

english_requirements = clean_text(
    get_section_text("English language requirements")
)

fees_information = clean_text(
    get_section_text("Fees and scholarships")
)

application_process = clean_text(
    get_section_text("Application process")
)

career_opportunities = clean_text(
    get_section_text("Career opportunities")
)


# =========================================================
# 8. BASIC INFORMATION
# =========================================================

university_name = "University of Birmingham"


# Course level

course_level = None

if course_name and "msc" in course_name.lower():
    course_level = "Masters"


# Campus

campus_name = None

if course_name and "dubai" in course_name.lower():
    campus_name = "Dubai"


# Course sub-discipline

course_sub_discipline = None

if (
    course_name
    and "engineering management" in course_name.lower()
):
    course_sub_discipline = "Engineering Management"


# =========================================================
# 9. TUITION FEE
# =========================================================

full_time_fee = None

if fees_information:

    fee_match = re.search(
        r"AED\s*([\d,]+)\s*Full[-\s]?time",
        fees_information,
        re.IGNORECASE
    )

    if fee_match:
        full_time_fee = int(
            fee_match.group(1).replace(",", "")
        )


# =========================================================
# 10. SEARCH PAGE KEYWORDS
# =========================================================

page_text = soup.get_text(
    " ",
    strip=True
)

print("\n================================")
print("KEYWORDS FOUND")
print("================================")

keywords = [
    "Duration",
    "Full-time",
    "Part-time",
    "Tuition",
    "Fees",
    "Application",
    "September",
    "January",
    "English",
    "Deadline",
    "Dubai",
    "International"
]

for keyword in keywords:

    if keyword.lower() in page_text.lower():
        print(keyword, ": Found")
    else:
        print(keyword, ": Not found")


# =========================================================
# 11. SOURCE INFORMATION
# =========================================================

source_url = url

last_verified_date = "2026-08-18"


# =========================================================
# 12. PRINT COURSE INFORMATION
# =========================================================

print("\n================================")
print("COURSE INFORMATION")
print("================================")

print("\nCourse Name:")
print(course_name)

print("\nCourse Overview:")
print(course_overview)

print("\nCourse Structure:")
print(course_structure)

print("\nWhy Study:")
print(why_study)

print("\nCourse Delivery:")
print(course_delivery)

print("\nModule Information:")
print(module_information)

print("\nEntry Requirements:")
print(entry_requirements)

print("\nEnglish Requirements:")
print(english_requirements)

print("\nFees Information:")
print(fees_information)

print("\nApplication Process:")
print(application_process)

print("\nCareer Opportunities:")
print(career_opportunities)


# =========================================================
# 13. PRINT BASIC INFORMATION
# =========================================================

print("\n================================")
print("BASIC INFORMATION")
print("================================")

print("\nUniversity:")
print(university_name)

print("\nCampus:")
print(campus_name)

print("\nCourse Level:")
print(course_level)

print("\nCourse Sub-Discipline:")
print(course_sub_discipline)


# =========================================================
# 14. PRINT SOURCE
# =========================================================

print("\n================================")
print("SOURCE INFORMATION")
print("================================")

print("\nSource URL:")
print(source_url)

print("\nLast Verified Date:")
print(last_verified_date)


# =========================================================
# 15. PRINT TUITION FEE
# =========================================================

print("\n================================")
print("TUITION")
print("================================")

print("\nFull-Time Tuition Fee:")
print(full_time_fee)


# =========================================================
# 16. COMPLETED
# =========================================================

print("\n================================")
print("SCRAPING COMPLETED")
print("================================")
# =========================================================
# 15. CREATE COURSE JSON
# =========================================================

course = {
    "courseName": course_name,

    "universityName": university_name,

    "campusName": campus_name,

    "courseLevel": course_level,

    "courseSubDiscipline": course_sub_discipline,

    "courseTaughtLanguages": [
        "English"
    ],

    "attendanceType": "FULL-TIME",

    "duration": "1 year",

    "durationInMonths": 12,

    "firstYearTuitionFees": {
        "currency": "AED",
        "amount": full_time_fee
    },

    "totalTuitionFee": None,

    "applicationFeeWaived": None,

    "applicationFeeAmount": None,

    "courseURL": url,

    "internationalApplicationDeadline": None,

    "domesticApplicationDeadline": None,

    "intakeYears": [
        {
            "year": 2026,
            "month": [
                "September"
            ]
        }
    ],

    "entry_requirements": entry_requirements,

    "requiredDocuments": None,

    "courseDescription": course_overview,

    "careerOpportunities": career_opportunities,

    "acceptanceRate": None,

    "sourceUrl": source_url,

    "lastVerifiedDate": last_verified_date
}


# =========================================================
# 16. SAVE COURSE JSON
# =========================================================

import json

with open(
    "course.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        [course],
        file,
        indent=2,
        ensure_ascii=False
    )


print("\n================================")
print("COURSE JSON CREATED")
print("================================")

print("\ncourse.json created successfully!")