from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

files={"Class_9":"Student_Report_class9.xlsx",
       "Class_10":"Student_Report_class10.xlsx",
       "Class_11":"Student_Report_class11.xlsx",
       "Class_12":"Student_Report_class12.xlsx"}

ADMIN_ID="admin"
ADMIN_PASS="admin123"
STUDENT_PASS="1234"

@app.route("/")
def home():
    return render_template("login.html")


@app.route("/admin", methods=["POST"])
def adminlogin():
    dataset=request.form.get("dataset")
    admin_id=request.form.get("admin_id")
    password=request.form.get("password")
    if admin_id==ADMIN_ID and password==ADMIN_PASS:
        filename=files[dataset]
        df_summary=pd.read_excel(filename, sheet_name="Summary_report")
        df_failure=pd.read_excel(filename, sheet_name="Failure_rate")
        df_risk=pd.read_excel(filename, sheet_name="Student_at_Risk")
        

        tables={
          "Summary":df_summary.to_html(classes="table", index=False),"Failure Rate":df_failure.to_html  (classes="table", index=False),
          "Student at Risk":df_risk.to_html(classes="table", index=False)}


        return render_template("admin.html",tables=tables, dataset=dataset)
    else:
        return "Invalid Credentials"

    


@app.route("/student", methods=["POST"])
def studentlogin():
    dataset=request.form.get("dataset")
    student_id=request.form.get("student_id")
    password=request.form.get("password")

    if password!=STUDENT_PASS:
        return "Invalid Credentials"

    filename=files[dataset]
    df_cleaned=pd.read_excel(filename, sheet_name="Cleaned Data")
    student=df_cleaned[df_cleaned["Student_ID"].astype(str)==str(student_id)]
    
    if not student.empty:
        student_table=student.to_html(classes="table", index=False)
        return render_template("student.html", student_table=student_table, dataset=dataset)

    else:
        return "Student ID not found"



if __name__ == "__main__":
  app.run(host="0.0.0.0", port=5000, debug=True)


    
