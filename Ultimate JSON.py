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
  
