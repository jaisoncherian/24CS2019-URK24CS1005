from flask  import Flask,render_template,request,redirect
app=Flask(__name__)

students=[
    {"name":"mack","regno":101},
    {"name":"jaison","regno":102}
]
#create api service for root
@app.route('/')
def home():
    return  render_template('index.html',students=students)
@app.route('/addstudent',methods=['POST'])
def save():
    student={
        "name":request.form['name'],
        "regno":request.form['regno']
        }
    students.append(student)
    return redirect('/')
@app.route('/delete/<student_name>')
def delete(student_name):
    global students
    students=[s for s in students if s['name']!=student_name]
    return  redirect('/')
    

if __name__=='__main__':
    app.run(debug=True)

