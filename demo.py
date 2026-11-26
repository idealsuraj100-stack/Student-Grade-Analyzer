
# # # # # # import pandas as pd 

# # # # # # df=pd.read_csv("student_records.csv")
# # # # # # H=df.head()
# # # # # # print(H)

# # # # # # #Information 
# # # # # # #

# # # # # # avg=df["Age"].mean()
# # # # # # print(avg)




# # # # # # output_file="Student_Grade_Report.xlsx"
# # # # # # with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
# # # # # #     df.to_excel(writer,sheet_name="All Report", index=False)
   
# # # # # #     # Sheet 1-
# # # # # #     student_at_risk_df.to_excel(writer, sheet_name="Student_at_Risk", index=False)

# # # # # #     # Sheet 2-
# # # # # #     failure_df.to_excel(writer, sheet_name="Failure_rate", index=False)

# # # # # #     # Sheet 3-
# # # # # #     Average_age.to_excel(writer, sheet_name="Average_age", index=False)

# # # # # #     # Sheet 3-
# # # # # #     Summary.to_excel(writer, sheet_name="Summary")


# # # # # # print(f"Result in Excel{output_file}")







# # # # # # output_file_1="Student_Grade_Report.xlsx"
# # # # # #     with pd.ExcelWriter(output_file_1, engine="openpyxl") as writer:
# # # # # #         df.to_excel(writer, sheet_name="All Report", index=False)
# # # # # #         print(df)
    
# # # # # #     # Sheet 2-
# # # # # #     output_file_2="Student_at_Risk.xlsx"
# # # # # #     with pd.ExcelWriter(output_file_2, engine="openpyxl") as writer:
# # # # # #         student_at_risk_df.to_excel(writer, sheet_name="Student_at_Risk", index=False)
# # # # # #         print(student_at_risk_df)

# # # # # #     # Sheet 3-
# # # # # #     output_file_3="Failure_rate.xlsx"
# # # # # #     with pd.ExcelWriter(output_file_3, engine="openpyxl") as writer:
# # # # # #         failure_df.to_excel(writer, sheet_name="Failure_rate", index=False)
# # # # # #         print(failure_df)

# # # # # #     # Sheet 4-
# # # # # #     output_file_4="Average_Age.xlsx"
# # # # # #     with pd.ExcelWriter(output_file_4, engine="openpyxl") as writer:
# # # # # #         Average_age.to_excel(writer, sheet_name="Average_age", index=False)
# # # # # #         print(Average_age)

# # # # # #     # Sheet 5-
# # # # # #     output_file_5="Summary_Report.xlsx"
# # # # # #     with pd.ExcelWriter(output_file_5, engine="openpyxl") as writer:
# # # # # #         Summary.to_excel(writer, sheet_name="Summary")
# # # # # #         print(Summary)




# # # # #     #Sheet 1-

# # # # #     # with pd.ExcelWriter(f"Student_Grade_Report{cls}.xlsx") as writer:
# # # # #     #     class_df.to_excel(writer, sheet_name="Cleaned Data", index=False)

# # # # #     # Generated_files.append(f"Student_Grade_Report{cls}.xlsx")
    
# # # # #     # # Sheet 2-
    
# # # # #     # with pd.ExcelWriter(f"Student_At_Risk{cls}.xlsx") as writer:
# # # # #     #     student_at_risk_df.to_excel(writer, sheet_name="Student_at_Risk", index=False)
        
# # # # #     # Generated_files.append(f"Student_At_Risk{cls}.xlsx")
    

# # # # #     # # Sheet 3-
    
# # # # #     # with pd.ExcelWriter(f"Failure_Rate{cls}.xlsx") as writer:
# # # # #     #     failure_df.to_excel(writer, sheet_name="Failure_rate", index=False)
    
# # # # #     # Generated_files.append(f"Failure_Rate{cls}.xlsx")


# # # # #     # # Sheet 4-
    
# # # # #     # with pd.ExcelWriter(f"Summary Report{cls}.xlsx") as writer:
# # # # #     #     Summary.to_excel(writer, sheet_name="Summary")
        
# # # # #     # Generated_files.append(f"Summary Report{cls}.xlsx")

# # # # #     #"Top_Performance":[class_df.loc[class_df["Rank"]==1, "Name"].values[0]]









# # # # #     import pandas as pd
# # # # # import numpy as np

# # # # # df=pd.read_csv("student_records.csv")
# # # # # print(df.head())

# # # # # print(df.info())

# # # # # #--------------------
# # # # # #   Fix datatype
# # # # # #--------------------

# # # # # df["Gender"]=df["Gender"].str.strip().str.upper()
# # # # # Gender_map={"Male":"M", "Female":"F", "MALE":"M", "M":"M", "FEMALE":"F", "F":"F"}
# # # # # df["Gender"]=df["Gender"].map(Gender_map)


# # # # # #Remove extra space--
# # # # # subject_cols=["Attendance_Percentage","Mathematics", "Science", "English", "Social_Studies", "Computer_Science", "Hindi"]
# # # # # df[subject_cols]=df[subject_cols].apply(lambda x: x.astype(str).str.strip())

# # # # # #Change data type to numeric--
# # # # # for cols in ["Attendance_Percentage","Mathematics", "Science", "English", "Social_Studies", "Computer_Science", "Hindi"]:
# # # # #     df[cols] = df[cols].apply(pd.to_numeric, errors="coerce")

# # # # # #-----------------------
# # # # # #   Data cleaning
# # # # # #-----------------------

# # # # # for col in ["Attendance_Percentage", "Mathematics", "Science", "English", "Social_Studies", "Computer_Science", "Hindi"]:
# # # # #     df[col]=df[col].fillna(df[col].mean())

# # # # # print(df.head(2))

# # # # # #------------------
# # # # # #   Remove Duplicates
# # # # # #-------------------

# # # # # df=df.drop_duplicates()


# # # # # #---------------------------------------------------
# # # # # #Ensure Marks and Attendance_Percentage within 0-100
# # # # # #---------------------------------------------------

# # # # # df["Attendance_Percentage"]=df["Attendance_Percentage"].clip(0, 100)
# # # # # for i in ["Mathematics", "Science", "English", "Social_Studies", "Computer_Science", "Hindi"]:
# # # # #     df[i]=df[i].clip(0,100)


# # # # # #-----------------
# # # # # #   Compute Grade
# # # # # #-----------------

# # # # # def assign_grade(marks):
# # # # #     if marks>=90:
# # # # #         return "A"
# # # # #     elif marks>=80:
# # # # #         return "B"
# # # # #     elif marks>=70:
# # # # #         return "C"
# # # # #     elif marks>=60:
# # # # #         return "D"
# # # # #     elif marks>=40:
# # # # #         return "E"
# # # # #     else:
# # # # #         return "F"

# # # # # #------------------------
# # # # # #Apply grade per subject
# # # # # #------------------------

# # # # # for col in ["Mathematics", "Science", "English", "Social_Studies", "Computer_Science", "Hindi"]:
# # # # #     df[col+"_Grade"]=df[col].apply(assign_grade)
# # # # # print(df)


# # # # # #---------------
# # # # # #   Ranking
# # # # # #---------------

# # # # # df["Total"]=df[["Mathematics", "Science", "English", "Social_Studies", "Computer_Science", "Hindi"]].sum(axis=1)

# # # # # df["Average"]=df["Total"]/6

# # # # # df["Rank"]=df["Total"].rank(method="dense",ascending=False).astype(int)


# # # # # #---------------------
# # # # # #   Student at Risk
# # # # # #--------------------- 

# # # # # df["At_risk"]=np.where((df["Attendance_Percentage"]<75) & (df["Average"]<50), True, False)


# # # # # df["Final_grade"]=df["Average"].apply(assign_grade)


# # # # # import pandas as pd
# # # # # for cls in sorted(df["Class"].unique()):
# # # # #     class_df=df[df["Class"]==cls]

# # # # # #--------------------
# # # # # #   Failure rate
# # # # # #--------------------

# # # # #     failure_rates={}
# # # # #     for i in ["Mathematics", "Science", "English", "Social_Studies", "Computer_Science", "Hindi"]:
# # # # #         failure_rates[i]=(class_df[i]<40).mean()*100
# # # # #     failure_df=pd.DataFrame(list(failure_rates.items()),columns=["Subject", "Failure_Rates(%)"])
# # # # #     print(failure_df)



# # # # #     student_at_risk_df=class_df[class_df["At_risk"]==True]
# # # # #     print(student_at_risk_df)

# # # # #     #------------------------------------
# # # # #     #   Graph Grade vs number of Student
# # # # #     #------------------------------------

# # # # #     import matplotlib
# # # # #     matplotlib.use("Agg")
# # # # #     import matplotlib.pyplot as plt 
# # # # #     grade_counts=class_df["Final_grade"].value_counts().sort_index()

# # # # #     plt.bar(grade_counts.index, grade_counts.values, edgecolor="black" )
# # # # #     plt.xlabel("Student Grade")
# # # # #     plt.ylabel("Number of Students")
# # # # #     plt.savefig(f"Class{cls}_Grade.png")
# # # # #     plt.close()


# # # # #     #----------------------
# # # # #     #   Summary Report
# # # # #     #----------------------
# # # # #     top_perf=class_df.loc[class_df["Rank"]==1, "Name"]
# # # # #     if not top_perf.empty:
# # # # #         top_perf_name=top_perf.values[0]
# # # # #     else:
# # # # #         top_perf_name="N/A"
# # # # #     Summary=pd.DataFrame({
# # # # #         "Class":[cls],
# # # # #         "Total Student":[len(class_df)],
# # # # #         "Pass(%)":[(class_df["Average"]>=40).mean()*100],
# # # # #         "Fail(%)":[(class_df["Average"]<40).mean()*100],
# # # # #         "Top_Performance":[top_perf_name]
# # # # #     })
# # # # #     print(Summary)

# # # # #     #---------------------
# # # # #     #   Report in excel
# # # # #     #---------------------

# # # # #     #Sheet 1-
# # # # #     output_file=f"Student_Report_class{cls}.xlsx"
# # # # #     with pd.ExcelWriter(output_file,
# # # # #     engine="openpyxl") as writer:
# # # # #         class_df.to_excel(writer, sheet_name="Cleaned Data", index=False)

    
# # # # #     # Sheet 2-
# # # # #         student_at_risk_df.to_excel(writer, sheet_name="Student_at_Risk", index=False)
        

# # # # #     # Sheet 3-
# # # # #         failure_df.to_excel(writer, sheet_name="Failure_rate", index=False)

# # # # #     # Sheet 4-
# # # # #         Summary.to_excel(writer, sheet_name="Summary", index=False)
    


# # # # # print(f"Succesfully generated report:{output_file}")

    




    








# # # # from flask import Flask, render_template, request
# # # # import pandas as pd

# # # # app = Flask(__name__)

# # # # files={"Class_9":"Student_Report_class9.xlsx",
# # # #        "Class_10":"Student_Report_class10.xlsx",
# # # #        "Class_11":"Student_Report_class11.xlsx",
# # # #        "Class_12":"Student_Report_class12.xlsx"}

# # # # ADMIN_ID="admin"
# # # # ADMIN_PASS="admin123"
# # # # STUDENT_PASS="1234"

# # # # @app.route("/")
# # # # def home():
# # # #     return render_template("login.html")


# # # # @app.route("/admin", methods=["POST"])
# # # # def adminlogin():
# # # #     dataset=request.form.get("dataset")
# # # #     admin_id=request.form.get("admin_id")
# # # #     password=request.form.get("password")
    
# # # #     if admin_id==ADMIN_ID and password==ADMIN_PASS:
# # # #         filename=files[dataset]
# # # #         df_summary=pd.read_excel(filename, sheet_name="Summary")
# # # #         df_failure=pd.read_excel(filename, sheet_name="Failure_rate")
# # # #         df_risk=pd.read_excel(filename, sheet_name="Student_at_Risk")
        

# # # #         tables={
# # # #             "Summary":df_summary.to_html(classes="table", index=False),
# # # #             "Failure Rate":df_failure.to_html(classes="table", index=False),
# # # #             "Student at Risk":df_risk.to_html(classes="table", index=False)
            
# # # #         }


# # # #         return render_template("admin.html",tables=tables, dataset=dataset)
# # # #     else:
# # # #         return "Invalid Credentials"

    


# # # # @app.route("/student", methods=["POST"])
# # # # def studentlogin():
# # # #     dataset=request.form.get("dataset")
# # # #     student_id=request.form.get("student_id")
# # # #     password=request.form.get("password")

# # # #     if password!=STUDENT_PASS:
# # # #         return "Invalid Credentials"

# # # #     filename=files[dataset]
# # # #     df_cleaned=pd.read_excel(filename, sheet_name="Cleaned Data")
# # # #     student=df_cleaned[df_cleaned["Student_ID"].astype(str)==str(student_id)]
# # # #     if not student.empty:
# # # #         student_table=student.to_html(classes="table", index=False)
        
# # # #         return render_template("student.html", student_table=student_table, dataset=dataset)

# # # #     else:
# # # #         return "Student ID not found"



# # # # if __name__ == "__main__":
# # # #     app.run(host="0.0.0.0", port=5000, debug=True)





















# # # <!doctype html>
# # # <html lang="en">
# # #   <head>
# # #     <meta charset="utf-8">
# # #     <meta name="viewport" content="width=device-width, initial-scale=1">
# # #     <title>Student Grade Analyzer</title>
# # #     <style>
# # #       body{
# # #         background-color: antiquewhite;
# # #         text-align: center;
# # #       }
# # #       h1 {
# # #         color: blue; margin-top: 20px auto;
# # #       }

# # #       .container{margin: 20px auto;
# # #       padding: 15px; background: white;
# # #       border-radius: 8px; box-shadow: 0 0 5px brown;
# # #       }

# # #       intput, select{padding: 8px; margin: 8px;
# # #       }
# # #       button{
# # #         cursor:pointer; color:white;
# # #         border-radius: 4px;
# # #         background: blue; 
# # #         padding: 8px 16px;
# # #       }
# # #       button:hover{background-color: brown;
        
# # #       }


# # #     </style>
# # #   </head>
# # #   <body>
# # #     <h1>Student Grade Analyzer</h1>
# # #     <div class="container">
# # #       <h2> Admin Login</h2>
# # #       <form action="/admin" method="post">
# # #         <input type="text" name="admin_id" placeholder="Admin Id"><br>
# # #         <input type="password"  name="password" placeholder="Password"><br>
# # #         <select name="dataset">
# # #           <option value="Class_9">Class_9</option>
# # #           <option value="Class_10">Class_10</option>
# # #           <option value="Class_11">Class_11</option>
# # #           <option value="Class_12">Class_12</option>
# # #         </select><br>
# # #         <button type="submit">Login</button>
# # #       </form>
# # #     </div>

# # #     <div class="container">
# # #       <h2>Student Login</h2>
# # #       <form action="/student" method="post">
# # #         <input type="text" name="student_id" placeholder="Student ID"><br>
# # #         <input type="password"  name="password" placeholder="Password"><br>
# # #         <select name="dataset">
# # #           <option value="Class_9">Class_9</option>
# # #           <option value="Class_10">Class_10</option>
# # #           <option value="Class_11">Class_11</option>
# # #           <option value="Class_12">Class_12</option>
# # #         </select><br>
# # #         <button type="submit">Login</button>
# # #       </form>
# # #     </div>
# # #   </body>
# # # </html>





















# # <!doctype html>
# # <html lang="en">
# #   <head>
# #     <meta charset="utf-8">
# #     <meta name="viewport" content="width=device-width, initial-scale=1">
# #     <title>Student Login</title>
# #     <style>
# #       body{text-align: center; font-family: Arial, Helvetica, sans-serif; background: white;
# #       }
# #       h1{
# #         color: blue; text-align: center;
# #       }
# #       h2{
# #         color: gray; margin-top: 20px;
# #       }
# #       table{
# #         border-collapse: collapse; margin: 20px;
# #       }
# #       th, td{border: 1px solid white; padding: 8px;
# #       text-align: center;
# #       }
# #       th{
# #         background: blue; color: white;
# #       }
# #     </style>
# #   </head>
# #   <body>
# #     <h1>Admin Dashboard({{dataset}})</h1>

# #     <h2> Summary</h2>
# #     {{tables["Summary"]|safe}}

# #     <h2> Failure Rate</h2>
# #     {{tables["Failure Rate"]|safe}}

# #     <h2> Student at Risk</h2>
# #     {{tables["Student at Risk"]|safe}}    
# #   </body>
# # </html>






















# <!doctype html>
# <html lang="en">
#   <head>
#     <meta charset="utf-8">
#     <meta name="viewport" content="width=device-width, initial-scale=1">
#     <title>Student Login</title>
#     <style>
#       body{text-align: center; font-family: Arial, Helvetica, sans-serif; background: white;
#       }
#       h1{
#         color: blue; text-align: center;
#       }
#       h2{
#         color: gray; margin-top: 20px;
#       }
#       table{
#         border-collapse: collapse; margin: 20px;
#       }
#       th, td{border: 1px solid white; padding: 8px;
#       text-align: center;
#       }
#       th{
#         background: blue; color: white;
#       }
#     </style>
#   </head>
#   <body>
#     <h1>Student Dashboard({{dataset}})</h1>
#     {% for table in student_table %}
#       {{table|safe}}
#     {% endfor %}
#   </body>
# </html>









# {% for table in student_table %}
#       {{table|safe}}
#     {% endfor %}





