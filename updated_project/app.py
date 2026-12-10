from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import sqlite3, os, random
from datetime import datetime
from functools import wraps
from urllib.parse import quote_plus

BASE_DIR=os.path.abspath(os.path.dirname(__file__)); DB_PATH=os.path.join(BASE_DIR,'academic_support.db')
UPLOAD_DIR=os.path.join(BASE_DIR,'uploads'); os.makedirs(UPLOAD_DIR,exist_ok=True)
app=Flask(__name__); app.secret_key='academic-support-demo-change-before-deployment'; app.config['UPLOAD_FOLDER']=UPLOAD_DIR; app.config['MAX_CONTENT_LENGTH']=10*1024*1024
SUBJECTS=['Data Structures','Digital Principles and Computer Organisation','Discrete Mathematics','Environmental Science and Sustainability','Artificial Intelligence','OOPs with Java']

# Each item: question, options, answer, exact concept/topic
BANK={
'Data Structures':[
('Which data structure follows LIFO?',['Queue','Stack','Tree','Graph'],'Stack','Stack'),('Which traversal visits root first?',['Inorder','Postorder','Preorder','Level order'],'Preorder','Tree Traversals'),('Which structure is used by BFS?',['Stack','Queue','Heap','Array'],'Queue','Breadth First Search'),('Average binary search time complexity?',['O(n)','O(log n)','O(n²)','O(1)'],'O(log n)','Binary Search'),('Which sort repeatedly selects the smallest remaining item?',['Merge','Quick','Selection','Heap'],'Selection','Selection Sort'),('Which structure stores nodes with links?',['Array','Linked List','Matrix','String'],'Linked List','Linked Lists'),('A node in a binary tree has at most how many children?',['1','2','3','4'],'2','Binary Trees'),('DFS commonly uses which structure?',['Queue','Stack','Heap','Hash table'],'Stack','Depth First Search'),('Which technique divides a problem into smaller subproblems?',['Greedy','Divide and Conquer','Brute force','Backtracking'],'Divide and Conquer','Merge Sort'),('A hash function maps a key to a:',['Tree','Index','Queue','Pointer'],'Index','Hashing'),('Which traversal of BST gives sorted order?',['Preorder','Postorder','Inorder','Level order'],'Inorder','Tree Traversals'),('Which algorithm finds a minimum spanning tree?',['Prim','Binary Search','BFS only','Insertion Sort'],'Prim','Minimum Spanning Tree')],
'Digital Principles and Computer Organisation':[
('Which gate gives 1 only when all inputs are 1?',['OR','XOR','AND','NOR'],'AND','Logic Gates'),('Which unit performs arithmetic and logic operations?',['Control Unit','ALU','Register','Cache'],'ALU','CPU Organisation'),('Which memory is volatile?',['ROM','SSD','RAM','Flash'],'RAM','Memory Hierarchy'),('Decimal 5 in binary is:',['100','101','110','111'],'101','Number Systems'),('A half adder has:',['1 input','2 inputs','3 inputs','4 inputs'],'2 inputs','Combinational Circuits'),('Which flip-flop toggles when T=1?',['D','SR','T','JK only when J=0'],'T','Flip-Flops'),('Which architecture stores instructions and data in same memory?',['Harvard','Von Neumann','Distributed','Parallel'],'Von Neumann','Computer Architecture'),('Which register stores the address of next instruction?',['IR','PC','ACC','MAR only'],'PC','Instruction Cycle'),('Cache memory is placed to reduce average:',['Power','Memory access time','Disk size','Instruction count'],'Memory access time','Cache Memory'),('DMA stands for:',['Direct Memory Access','Data Mode Access','Digital Memory Array','Direct Machine Address'],'Direct Memory Access','DMA'),('Which is a universal gate?',['AND','OR','NAND','XOR'],'NAND','Logic Gates'),('A multiplexer is a:',['Data selector','Counter','Memory cell','Flip-flop'],'Data selector','Multiplexers')],
'Discrete Mathematics':[
('A relation that is reflexive, symmetric and transitive is:',['Partial order','Equivalence relation','Function','Bijective relation'],'Equivalence relation','Equivalence Relations'),('A connected graph with no cycles is a:',['Tree','Complete graph','Multigraph','Directed graph'],'Tree','Trees in Graph Theory'),('A set with 2 elements has how many subsets?',['2','3','4','8'],'4','Power Sets'),('Every pair of distinct vertices connected describes:',['Null graph','Complete graph','Tree','Path'],'Complete graph','Graph Types'),('A statement that is always true is a:',['Contradiction','Tautology','Contingency','Predicate'],'Tautology','Propositional Logic'),('The number of edges in a tree with n vertices is:',['n','n+1','n-1','2n'],'n-1','Trees in Graph Theory'),('A graph with no odd-degree vertices is called:',['Eulerian candidate','Complete','Bipartite always','Null'],'Eulerian candidate','Eulerian Graphs'),('Which principle counts objects placed in boxes?',['Bayes theorem','Pigeonhole principle','De Morgan law','Induction'],'Pigeonhole principle','Pigeonhole Principle'),('A partially ordered set is commonly called:',['Poset','Ring','Group','Field'],'Poset','Partially Ordered Sets'),('The inverse of a bijection is:',['Not a function','A bijection','Many-to-one','Constant'],'A bijection','Functions'),('A graph with vertices split into two independent sets is:',['Complete','Bipartite','Regular only','Null'],'Bipartite','Bipartite Graphs'),('A proposition and its negation cannot both be true:',['True','False','Sometimes','Only in graphs'],'True','Propositional Logic')],
'Environmental Science and Sustainability':[
('Which gas is a major greenhouse gas?',['Oxygen','Carbon dioxide','Helium','Neon'],'Carbon dioxide','Greenhouse Effect'),('The 3Rs stand for:',['Reduce Reuse Recycle','Read Record Repeat','Reuse Repair Remove','Reduce Return Recover'],'Reduce Reuse Recycle','Waste Management'),('Which is renewable energy?',['Coal','Petroleum','Solar','Natural gas'],'Solar','Renewable Energy'),('Which layer protects Earth from much UV radiation?',['Troposphere','Ozone layer','Mantle','Core'],'Ozone layer','Ozone Depletion'),('Rainwater harvesting mainly helps to:',['Increase waste','Recharge groundwater','Increase pollution','Reduce soil'],'Recharge groundwater','Water Conservation'),('Biodiversity means variety of:',['Only plants','Life forms','Only climate','Rocks'],'Life forms','Biodiversity'),('Which is biodegradable?',['Plastic bottle','Glass','Vegetable peel','Aluminium can'],'Vegetable peel','Waste Management'),('The main source of solar energy is:',['Moon','Sun','Wind','Ocean'],'Sun','Renewable Energy'),('Deforestation can increase:',['Soil erosion','Oxygen production','Groundwater always','Biodiversity'],'Soil erosion','Deforestation'),('Sustainable development considers:',['Only economy','Present and future needs','Only industry','Only transport'],'Present and future needs','Sustainable Development'),('Which pollutant is linked to acid rain?',['Sulphur dioxide','Oxygen','Hydrogen','Helium'],'Sulphur dioxide','Air Pollution'),('Composting converts organic waste into:',['Plastic','Manure','Metal','Fuel only'],'Manure','Composting')],
'Artificial Intelligence':[
('Which search algorithm uses a heuristic function?',['BFS','A* Search','DFS','Uniform Cost only'],'A* Search','A* Search'),('PEAS stands for:',['Performance Environment Actuators Sensors','Program Events Actions States','Plan Execute Analyse Solve','None'],'Performance Environment Actuators Sensors','PEAS and Intelligent Agents'),('Which is a local search algorithm?',['Hill Climbing','Binary Search','Merge Sort','BFS only'],'Hill Climbing','Hill Climbing'),('An agent perceives the environment using:',['Actuators','Sensors','Compiler','Database'],'Sensors','Intelligent Agents'),('In A*, evaluation function is:',['g+h','g-h','g×h','h only'],'g+h','A* Search'),('A heuristic estimates:',['Exact future cost always','Cost to goal','CPU speed','Memory size'],'Cost to goal','Heuristic Search'),('Simulated annealing sometimes accepts:',['Only better states','Worse states probabilistically','No states','Only goal states'],'Worse states probabilistically','Simulated Annealing'),('A rational agent selects actions to maximize:',['Randomness','Expected performance measure','Memory','Program length'],'Expected performance measure','Rational Agents'),('Breadth-first search expands nodes by:',['Deepest first','Shallowest first','Lowest heuristic only','Random order'],'Shallowest first','Uninformed Search'),('A problem-solving agent typically uses:',['Goal formulation','Only sensors','Only database','No state'],'Goal formulation','Problem Solving Agents'),('A* is optimal under suitable conditions including:',['Admissible heuristic','Random heuristic','No path cost','Negative cycles'],'Admissible heuristic','A* Search'),('A state space represents:',['Possible states','Only final output','Only source code','Only sensors'],'Possible states','Search Space')],
'OOPs with Java':[
('Which concept allows one class to acquire another class properties?',['Encapsulation','Inheritance','Polymorphism','Abstraction'],'Inheritance','Inheritance'),('Which keyword creates an object?',['class','this','new','static'],'new','Objects and Classes'),('Same method name with different parameters is:',['Overriding','Overloading','Casting','Hiding'],'Overloading','Method Overloading'),('Which access modifier is most restrictive?',['public','protected','default','private'],'private','Access Modifiers'),('Which keyword refers to current object?',['super','this','static','final'],'this','this Keyword'),('A constructor has the same name as:',['Package','Class','Method','Variable'],'Class','Constructors'),('Which keyword is used to inherit a class?',['implements','extends','inherits','super'],'extends','Inheritance'),('Runtime polymorphism is commonly achieved by:',['Overloading','Method overriding','Constructors','Static fields'],'Method overriding','Method Overriding'),('Which block is used to handle exceptions?',['try-catch','for','switch','class'],'try-catch','Exception Handling'),('An interface is implemented using:',['extends','implements','instanceof','package'],'implements','Interfaces'),('Which keyword prevents method overriding?',['static','final','new','void'],'final','Final Keyword'),('Encapsulation combines data and:',['Unrelated files','Methods operating on data','Only loops','Only packages'],'Methods operating on data','Encapsulation')]
}

# Curated subject-level Anna University paper collections; direct subject pages list actual paper PDFs.
PYQ={
'Data Structures':('CS3301','https://www.learnskart.in/pyq/CS3301-data-structures/'),
'Digital Principles and Computer Organisation':('CS3351','https://www.learnskart.in/pyq/CS3351-digital-principles-and-computer-organization/'),
'Discrete Mathematics':('MA3354','https://www.learnskart.in/pyq/MA3354-discrete-mathematics/'),
'Environmental Science and Sustainability':('GE3451','https://www.learnskart.in/pyq/GE3451-environmental-sciences-and-sustainability/'),
'Artificial Intelligence':('CS3491','https://www.learnskart.in/pyq/CS3491-artificial-intelligence-and-machine-learning/'),
'OOPs with Java':('CS3391','https://www.learnskart.in/pyq/CS3391-object-oriented-programming/')}
# Direct lesson links only where a stable video was verified; additional links are kept separate.
VIDEO={
'OOPs with Java':{'Inheritance':'https://www.youtube.com/watch?v=e-wI2ohC86s','Encapsulation':'https://www.youtube.com/watch?v=e-wI2ohC86s','Method Overloading':'https://www.youtube.com/watch?v=e-wI2ohC86s','Method Overriding':'https://www.youtube.com/watch?v=e-wI2ohC86s','Objects and Classes':'https://www.youtube.com/watch?v=e-wI2ohC86s'},
}
EXTRA={'Data Structures':[('Neso Academy – Data Structures course','https://www.nesoacademy.org/cs/01-data-structures')],
'Digital Principles and Computer Organisation':[('Neso Academy – Computer Organization lessons','https://www.nesoacademy.org/cs/04-computer-organization')],
'Discrete Mathematics':[('Discrete Mathematics learning resources','https://www.khanacademy.org/math/statistics-probability')],
'Environmental Science and Sustainability':[('UN Sustainable Development Goals','https://sdgs.un.org/goals')],
'Artificial Intelligence':[('Google Machine Learning / AI learning resources','https://developers.google.com/machine-learning')],
'OOPs with Java':[('Java official learning resources','https://dev.java/learn/') ]}

def db():
 c=sqlite3.connect(DB_PATH); c.row_factory=sqlite3.Row; return c

def init_db():
 with db() as c:
  c.execute('''CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY AUTOINCREMENT,username TEXT UNIQUE,password TEXT,role TEXT,full_name TEXT)''')
  c.execute('''CREATE TABLE IF NOT EXISTS records(id INTEGER PRIMARY KEY AUTOINCREMENT,student_id INTEGER,subject TEXT,cat REAL DEFAULT 0,lab REAL DEFAULT 0,attendance REAL DEFAULT 100,assignment_done INTEGER DEFAULT 0,assignment_total INTEGER DEFAULT 2,assignment_mark REAL DEFAULT 0,quiz_mark REAL DEFAULT 0,UNIQUE(student_id,subject))''')
  c.execute('''CREATE TABLE IF NOT EXISTS attempts(id INTEGER PRIMARY KEY AUTOINCREMENT,student_id INTEGER,subject TEXT,score INTEGER,total INTEGER,weak_topics TEXT,question_details TEXT,created_at TEXT)''')
  c.execute('''CREATE TABLE IF NOT EXISTS alerts(id INTEGER PRIMARY KEY AUTOINCREMENT,student_id INTEGER,subject TEXT,alert_type TEXT,message TEXT,active INTEGER DEFAULT 1,updated_at TEXT,UNIQUE(student_id,subject,alert_type))''')
  c.execute('''CREATE TABLE IF NOT EXISTS uploads(id INTEGER PRIMARY KEY AUTOINCREMENT,subject TEXT,filename TEXT,extracted_text TEXT,uploaded_at TEXT)''')
  # Add columns safely when upgrading an older prototype database.
  cols={r['name'] for r in c.execute('PRAGMA table_info(records)').fetchall()}
  for name,typ in [('assignment_mark','REAL DEFAULT 0'),('quiz_mark','REAL DEFAULT 0')]:
   if name not in cols: c.execute(f'ALTER TABLE records ADD COLUMN {name} {typ}')
  acols={r['name'] for r in c.execute('PRAGMA table_info(attempts)').fetchall()}
  if 'question_details' not in acols: c.execute('ALTER TABLE attempts ADD COLUMN question_details TEXT DEFAULT ""')
  if c.execute('SELECT COUNT(*) FROM users').fetchone()[0]==0:
   c.execute('INSERT INTO users(username,password,role,full_name) VALUES(?,?,?,?)',('faculty',generate_password_hash('faculty123'),'faculty','Faculty Demo'))
   names=['Aarav Kumar','Ananya S','Bharath R','Divya M','Harish K','Janani P','Kavin S','Mithra R','Naveen T','Priya V']
   for i,name in enumerate(names,1):
    uname=f'student{i}'; cur=c.execute('INSERT INTO users(username,password,role,full_name) VALUES(?,?,?,?)',(uname,generate_password_hash('student123'),'student',name)); sid=cur.lastrowid
    for j,sub in enumerate(SUBJECTS):
     # varied demonstration marks so both red/orange/green statuses are visible
     cat=[16,23,31,38,25,42,19,34,29,45][(i+j)%10]; lab=[18,29,35,41,22,44,20,32,37,46][(i*2+j)%10]
     att=[62,71,79,88,68,94,73,82,91,97][(i+j*2)%10]; done=[0,1,2,2,1,2,0,2,1,2][(i+j)%10]
     c.execute('INSERT INTO records(student_id,subject,cat,lab,attendance,assignment_done,assignment_total,assignment_mark,quiz_mark) VALUES(?,?,?,?,?,?,?,?,?)',(sid,sub,cat,lab,att,done,2,done*10,0))

def level(r):
 if r['attendance']<75 or r['cat']<20 or (r['cat']+r['lab'])<40: return 'red'
 if r['cat']<28 or r['lab']<25 or r['assignment_done']<r['assignment_total'] or r['quiz_mark']<50: return 'orange'
 return 'green'
def reasons(r):
 a=[]
 if r['attendance']<75:a.append(f"Low attendance ({r['attendance']:.0f}%)")
 if r['cat']<28:a.append(f"Low CAT internal mark ({r['cat']:.0f}/50)")
 if r['lab']<25:a.append(f"Low lab mark ({r['lab']:.0f}/50)")
 if r['assignment_done']<r['assignment_total']:a.append('Pending assignments')
 if r['quiz_mark'] and r['quiz_mark']<50:a.append(f"Low quiz mark ({r['quiz_mark']:.0f}%)")
 return a
def refresh_alerts():
 with db() as c:
  rows=c.execute('SELECT records.*,users.full_name FROM records JOIN users ON users.id=records.student_id').fetchall()
  for r in rows:
   # individual notifications for attendance and internal marks are explicit
   items=[]
   if r['attendance']<75: items.append(('attendance',f"{r['full_name']}: attendance is {r['attendance']:.0f}%, below the 75% alert threshold."))
   if r['cat']<28 or r['lab']<25: items.append(('internal',f"{r['full_name']}: internal marks need attention (CAT {r['cat']:.0f}/50, Lab {r['lab']:.0f}/50)."))
   if r['assignment_done']<r['assignment_total']: items.append(('assignment',f"{r['full_name']}: {r['assignment_total']-r['assignment_done']} assignment(s) pending."))
   active_types=[]
   for typ,msg in items:
    active_types.append(typ); c.execute('INSERT INTO alerts(student_id,subject,alert_type,message,active,updated_at) VALUES(?,?,?,?,1,?) ON CONFLICT(student_id,subject,alert_type) DO UPDATE SET message=excluded.message,active=1,updated_at=excluded.updated_at',(r['student_id'],r['subject'],typ,msg,datetime.now().isoformat(timespec='minutes')))
   if active_types:
    q=','.join('?'*len(active_types)); c.execute(f"UPDATE alerts SET active=0 WHERE student_id=? AND subject=? AND alert_type NOT IN ({q})",[r['student_id'],r['subject']]+active_types)
   else:c.execute('UPDATE alerts SET active=0 WHERE student_id=? AND subject=?',(r['student_id'],r['subject']))
def records(student_id=None):
 with db() as c:
  if student_id:return c.execute('SELECT * FROM records WHERE student_id=? ORDER BY subject',(student_id,)).fetchall()
  return c.execute('SELECT records.*,users.full_name,users.username FROM records JOIN users ON users.id=records.student_id ORDER BY users.full_name,records.subject').fetchall()
def login_required(role=None):
 def deco(fn):
  @wraps(fn)
  def wrap(*a,**kw):
   if not session.get('user_id'):return redirect(url_for('login'))
   if role and session.get('role')!=role: return redirect(url_for('dashboard'))
   return fn(*a,**kw)
  return wrap
 return deco
@app.route('/')
def index():return redirect(url_for('dashboard') if session.get('user_id') else url_for('login'))
@app.route('/login',methods=['GET','POST'])
def login():
 if request.method=='POST':
  with db() as c:u=c.execute('SELECT * FROM users WHERE username=?',(request.form.get('username','').strip(),)).fetchone()
  if u and check_password_hash(u['password'],request.form.get('password','')):
   session.update(user_id=u['id'],username=u['username'],role=u['role'],full_name=u['full_name']); return redirect(url_for('dashboard'))
  flash('Invalid username or password.','error')
 return render_template('login.html')
@app.route('/logout')
def logout():session.clear();return redirect(url_for('login'))
@app.route('/dashboard')
@login_required()
def dashboard():
 refresh_alerts()
 if session['role']=='faculty':
  allr=records(); by={}
  for r in allr: by.setdefault(r['student_id'],[]).append(r)
  students=[]
  with db() as c:
   for sid,rs in by.items():
    u=c.execute('SELECT username,full_name FROM users WHERE id=?',(sid,)).fetchone(); flagged=[r for r in rs if level(r)!='green']
    students.append({'id':sid,'username':u['username'],'name':u['full_name'],'records':rs,'flagged':flagged,'severity':0 if any(level(x)=='red' for x in flagged) else 1 if flagged else 2,'reasons':sorted(set(x for r in flagged for x in reasons(r)))})
   notifications=c.execute('SELECT alerts.*,users.full_name,users.username FROM alerts JOIN users ON users.id=alerts.student_id WHERE active=1 ORDER BY CASE alert_type WHEN "attendance" THEN 0 WHEN "internal" THEN 1 ELSE 2 END, full_name').fetchall()
  students.sort(key=lambda s:(s['severity'],-len(s['flagged']),s['name']))
  return render_template('faculty.html',students=students,notifications=notifications,student_count=len(students),attention=sum(bool(s['flagged']) for s in students),records=allr,subjects=SUBJECTS,level=level,reasons=reasons)
 rs=records(session['user_id'])
 with db() as c:
  alerts=c.execute('SELECT * FROM alerts WHERE student_id=? AND active=1 ORDER BY updated_at DESC',(session['user_id'],)).fetchall()
  attempts=c.execute('SELECT * FROM attempts WHERE student_id=? ORDER BY id DESC LIMIT 12',(session['user_id'],)).fetchall()
 return render_template('student.html',records=rs,level=level,reasons=reasons,alerts=alerts,attempts=attempts)
@app.route('/faculty/update',methods=['POST'])
@login_required('faculty')
def update_record():
 try:
  sid=int(request.form['student_id']); sub=request.form['subject']; vals=(float(request.form['cat']),float(request.form['lab']),float(request.form['attendance']),int(request.form['assignment_done']),int(request.form['assignment_total']),float(request.form['assignment_mark']),sid,sub)
  if not (0<=vals[0]<=50 and 0<=vals[1]<=50 and 0<=vals[2]<=100 and 0<=vals[3]<=vals[4]):raise ValueError()
  with db() as c:c.execute('UPDATE records SET cat=?,lab=?,attendance=?,assignment_done=?,assignment_total=?,assignment_mark=? WHERE student_id=? AND subject=?',vals)
  refresh_alerts();flash('Student record updated. Alerts refreshed.','success')
 except Exception:flash('Please enter valid marks and assignment counts.','error')
 return redirect(url_for('dashboard'))
@app.route('/quiz/<subject>')
@login_required('student')
def quiz(subject):
 if subject not in SUBJECTS:return redirect(url_for('dashboard'))
 with db() as c: r=c.execute('SELECT * FROM records WHERE student_id=? AND subject=?',(session['user_id'],subject)).fetchone()
 # All students can practise; students with red/orange status see mandatory label.
 qs=BANK[subject][:]; rng=random.Random(f"{session['user_id']}-{subject}-{datetime.now().timestamp()}-{random.random()}"); rng.shuffle(qs); qs=qs[:6]
 prepared=[]
 for q in qs:
  opts=q[1][:]; rng.shuffle(opts); prepared.append({'question':q[0],'options':opts,'answer':q[2],'topic':q[3]})
 session['active_quiz']={'subject':subject,'questions':prepared,'nonce':str(random.random())}
 return render_template('quiz.html',subject=subject,questions=prepared,mandatory=(level(r)!='green'))
@app.route('/quiz/submit',methods=['POST'])
@login_required('student')
def quiz_submit():
 data=session.pop('active_quiz',None)
 if not data:flash('Quiz expired. Start again.','error');return redirect(url_for('dashboard'))
 weak=[]; details=[]; score=0
 for i,q in enumerate(data['questions']):
  selected=request.form.get(f'q{i}',''); correct=selected==q['answer']
  if correct:score+=1
  else:weak.append(q['topic'])
  details.append({'question':q['question'],'topic':q['topic'],'selected':selected or 'Not answered','answer':q['answer'],'correct':correct})
 with db() as c:
  c.execute('INSERT INTO attempts(student_id,subject,score,total,weak_topics,question_details,created_at) VALUES(?,?,?,?,?,?,?)',(session['user_id'],data['subject'],score,len(details),', '.join(sorted(set(weak))) or 'No weak topics',str(details),datetime.now().isoformat(timespec='minutes')))
  avg=c.execute('SELECT AVG(score*100.0/total) FROM attempts WHERE student_id=? AND subject=?',(session['user_id'],data['subject'])).fetchone()[0] or 0
  c.execute('UPDATE records SET quiz_mark=? WHERE student_id=? AND subject=?',(avg,session['user_id'],data['subject']))
  previous=c.execute('SELECT weak_topics FROM attempts WHERE student_id=? AND subject=? ORDER BY id DESC LIMIT 1 OFFSET 1',(session['user_id'],data['subject'])).fetchone()
 refresh_alerts()
 return render_template('result.html',subject=data['subject'],score=score,total=len(details),weak_topics=sorted(set(weak)),details=details,previous=previous['weak_topics'] if previous else '')
@app.route('/resources/<subject>')
@login_required('student')
def resources(subject):
 if subject not in SUBJECTS:return redirect(url_for('dashboard'))
 with db() as c: a=c.execute('SELECT * FROM attempts WHERE student_id=? AND subject=? ORDER BY id DESC LIMIT 1',(session['user_id'],subject)).fetchone()
 weak=a['weak_topics'].split(', ') if a and a['weak_topics']!='No weak topics' else []
 videos=[]
 for topic in weak:
  direct=VIDEO.get(subject,{}).get(topic)
  if direct: videos.append({'topic':topic,'url':direct,'label':f'{topic} – topic lesson (YouTube)'})
  else: videos.append({'topic':topic,'url':'https://www.youtube.com/results?search_query='+quote_plus(subject+' '+topic+' explained tutorial'),'label':f'{topic} – focused YouTube results'})
 pyq_code,pyq_url=PYQ[subject]
 return render_template('resources.html',subject=subject,weak=weak,videos=videos,extras=EXTRA.get(subject,[]),pyq_code=pyq_code,pyq_url=pyq_url)
@app.route('/plan')
@login_required('student')
def plan():
 rs=records(session['user_id']); tasks=[]
 for r in rs:
  if level(r)!='green':tasks.append({'subject':r['subject'],'reason':', '.join(reasons(r)) or 'Quiz performance needs practice','task':'Revise the identified weak topic, finish pending work and retake the quiz.'})
 if not tasks:tasks=[{'subject':'All subjects','reason':'No active red/orange flags','task':'Continue weekly revision and attempt practice quizzes.'}]
 return render_template('plan.html',tasks=tasks)
@app.route('/faculty/upload',methods=['POST'])
@login_required('faculty')
def upload():
 sub=request.form.get('subject'); f=request.files.get('pdf')
 if sub not in SUBJECTS or not f or not f.filename.lower().endswith('.pdf'):flash('Choose a subject and PDF.','error');return redirect(url_for('dashboard'))
 name=secure_filename(f.filename); path=os.path.join(UPLOAD_DIR,name); f.save(path); extracted=''
 try:
  from pypdf import PdfReader; extracted='\n'.join(p.extract_text() or '' for p in PdfReader(path).pages)[:20000]
 except Exception:extracted='PDF saved; install pypdf for text extraction.'
 with db() as c:c.execute('INSERT INTO uploads(subject,filename,extracted_text,uploaded_at) VALUES(?,?,?,?)',(sub,name,extracted,datetime.now().isoformat(timespec='minutes')))
 flash(f'PDF uploaded for {sub}.','success');return redirect(url_for('dashboard'))
@app.errorhandler(413)
def too_large(e):flash('PDF exceeds 10 MB.','error');return redirect(url_for('dashboard'))
if __name__=='__main__':init_db();app.run(debug=True)
