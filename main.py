# import pandas as pd
# import numpy as np

# df=pd.read_csv("student_records.csv")
# print(df.head())

# print(df.info())

# #--------------------
# #   Fix datatype
# #--------------------

# df["Gender"]=df["Gender"].str.strip().str.upper()
# Gender_map={"Male":"M", "Female":"F", "MALE":"M", "M":"M", "FEMALE":"F", "F":"F"}
# df["Gender"]=df["Gender"].map(Gender_map)


# #Remove extra space--
# subject_cols=["Attendance_Percentage","Mathematics", "Science", "English", "Social_Studies", "Computer_Science", "Hindi"]
# df[subject_cols]=df[subject_cols].apply(lambda x: x.astype(str).str.strip())

# #Change data type to numeric--
# for cols in ["Attendance_Percentage","Mathematics", "Science", "English", "Social_Studies", "Computer_Science", "Hindi"]:
#     df[cols] = df[cols].apply(pd.to_numeric, errors="coerce")

# #-----------------------
# #   Data cleaning
# #-----------------------

# for col in ["Attendance_Percentage", "Mathematics", "Science", "English", "Social_Studies", "Computer_Science", "Hindi"]:
#     df[col]=df[col].fillna(df[col].mean())

# print(df.head(2))

# #------------------
# #   Remove Duplicates
# #-------------------

# df=df.drop_duplicates()


# #---------------------------------------------------
# #Ensure Marks and Attendance_Percentage within 0-100
# #---------------------------------------------------

# df["Attendance_Percentage"]=df["Attendance_Percentage"].clip(0, 100)
# for i in ["Mathematics", "Science", "English", "Social_Studies", "Computer_Science", "Hindi"]:
#     df[i]=df[i].clip(0,100)


# #-----------------
# #   Compute Grade
# #-----------------

# def assign_grade(marks):
#     if marks>=90:
#         return "A"
#     elif marks>=80:
#         return "B"
#     elif marks>=70:
#         return "C"
#     elif marks>=60:
#         return "D"
#     elif marks>=40:
#         return "E"
#     else:
#         return "F"

# #------------------------
# #Apply grade per subject
# #------------------------

# for col in ["Mathematics", "Science", "English", "Social_Studies", "Computer_Science", "Hindi"]:
#     df[col+"_Grade"]=df[col].apply(assign_grade)
# print(df)


# #---------------
# #   Ranking
# #---------------

# df["Total"]=df[["Mathematics", "Science", "English", "Social_Studies", "Computer_Science", "Hindi"]].sum(axis=1)

# df["Average"]=df["Total"]/6

# df["Rank"]=df["Total"].rank(method="dense",ascending=False).astype(int)


# #---------------------
# #   Student at Risk
# #--------------------- 

# df["At_risk"]=np.where((df["Attendance_Percentage"]<75) & (df["Average"]<50), True, False)


# df["Final_grade"]=df["Average"].apply(assign_grade)



# for cls in sorted(df["Class"].unique()):
#     class_df=df[df["Class"]==cls]

# #--------------------
# #   Failure rate
# #--------------------

#     failure_rates={}
#     for i in ["Mathematics", "Science", "English", "Social_Studies", "Computer_Science", "Hindi"]:
#         failure_rates[i]=(class_df[i]<40).mean()*100
#     failure_df=pd.DataFrame(list(failure_rates.items()),columns=["Subject", "Failure_Rates(%)"])
#     print(failure_df)



#     student_at_risk_df=class_df[class_df["At_risk"]==True]
#     print(student_at_risk_df)

#     #------------------------------------
#     #   Graph Grade vs number of Student
#     #------------------------------------

#     import matplotlib
#     matplotlib.use("Agg")
#     import matplotlib.pyplot as plt 
#     grade_counts=class_df["Final_grade"].value_counts().sort_index()

#     plt.bar(grade_counts.index, grade_counts.values, edgecolor="black" )
#     plt.xlabel("Student Grade")
#     plt.ylabel("Number of Students")
#     plt.savefig(f"Class{cls}_Grade.png")
#     plt.close()


#     #----------------------
#     #   Summary Report
#     #----------------------
#     top_perf=class_df.loc[class_df["Rank"]==1, "Name"]
#     if not top_perf.empty:
#         top_perf_name=top_perf.values[0]
#     else:
#         top_perf_name="N/A"
#     Summary=pd.DataFrame({
#         "Class":[cls],
#         "Total Student":[len(class_df)],
#         "Pass(%)":[(class_df["Average"]>=40).mean()*100],
#         "Fail(%)":[(class_df["Average"]<40).mean()*100],
#         "Top_Performance":[top_perf_name]
#     })
#     print(Summary)

#     #---------------------
#     #   Report in excel
#     #---------------------

#     #Sheet 1-
#     output_file=f"Student_Report_class{cls}.xlsx"
#     with pd.ExcelWriter(output_file,
#     engine="openpyxl") as writer:
#         class_df.to_excel(writer, sheet_name="Cleaned Data", index=False)

    
#     # Sheet 2-
#         student_at_risk_df.to_excel(writer, sheet_name="Student_at_Risk", index=False)
        

#     # Sheet 3-
#         failure_df.to_excel(writer, sheet_name="Failure_rate", index=False)

#     # Sheet 4-
#         Summary.to_excel(writer, sheet_name="Summary", index=False)
    


# print(f"Succesfully generated report:{output_file}")

    




    




