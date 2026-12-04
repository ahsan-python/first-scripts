import json
import os
from datetime import date
DATA = "workout_meals.json"
#Checking if json file exists
if os.path.exists(DATA):
  with open(DATA , "r")as f:
    return json.load(f)
else:  
    return {}
  
#Making dictionary
def dictionary(records , FILE):
  while True:
      record_type = input("Enter (workout/meal:").strip().lower()
          if record_type in ("workout","meal"):
            break
          print("Enter a "workout" or "meal".")
  while True:
        Title = input("Enter the title:").strip()
         if Title:
           break
         print("Title cannot be empty")
      
