# Traffic-Accident-Data-Analysis
1. Objective
The objective of this project is to analyze traffic accident data to identify important patterns related to:
•	Time of accidents 
•	Weather conditions  
•	Road conditions 
•	Accident hotspots  
The goal is to understand when and where accidents are most likely to occur and what factors contribute to them.
________________________________________
 2. Dataset Description
The dataset used is the US Accidents dataset available on Kaggle.
 Link: https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents 
Features used:
•	Start_Time → Accident time 
•	Weather_Condition → Weather during accident 
•	Sunrise_Sunset → Day or Night 
•	Traffic_Signal → Road signal presence 
•	Junction → Intersection data 
•	Amenity → Nearby facilities 
•	Start_Lat / Start_Lng → Location coordinates 
________________________________________
 3. Data Preprocessing
Steps performed:
•	Removed unnecessary columns 
•	Converted Start_Time to datetime format 
•	Extracted new features: 
o	Hour of accident 
o	Day of week 
•	Removed missing values 
________________________________________
 4. Exploratory Data Analysis (EDA)
 4.1 Accidents by Hour
•	Peak accident times: 
o	Morning (7 AM – 9 AM) 
o	Evening (4 PM – 7 PM) 
 Conclusion: Accidents are higher during rush hours due to traffic congestion.
________________________________________
4.2 Accidents by Day of Week
•	Weekdays show more accidents than weekends. 
•	Friday and Monday have the highest accident counts. 
Conclusion: Workdays have higher traffic load leading to more accidents.
