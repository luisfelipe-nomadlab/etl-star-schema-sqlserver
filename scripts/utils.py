import pyodbc


PATHS = [
  ("https://raw.githubusercontent.com/luisfelipe-nomadlab/datasets-hub/refs/heads/main/healt/patients.csv", "data/raw/patients.csv"), 
  ("https://raw.githubusercontent.com/luisfelipe-nomadlab/datasets-hub/refs/heads/main/healt/services_weekly.csv", "data/raw/services_weekly.csv"),
  ("https://raw.githubusercontent.com/luisfelipe-nomadlab/datasets-hub/refs/heads/main/healt/staff.csv", "data/raw/staff.csv"),
  ("https://raw.githubusercontent.com/luisfelipe-nomadlab/datasets-hub/refs/heads/main/healt/staff_schedule.csv", "data/raw/staff_schedule.csv")
]

FILES = [
  "data/raw/patients.csv",
  "data/raw/services_weekly.csv",
  "data/raw/staff.csv",
  "data/raw/staff_schedule.csv"
]

CURATED = [
    "data/curated/patients.csv",
    "data/curated/services_weekly.csv",
    "data/curated/staff.csv",
    "data/curated/staff_schedule.csv"
]

MAPPING = {
    "patients": CURATED[0],
    "services_weekly": CURATED[1],
    "staff": CURATED[2],
    "staff_schedule": CURATED[3]
}
