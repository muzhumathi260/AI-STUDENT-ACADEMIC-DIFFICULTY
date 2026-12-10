AI-BASED EARLY DETECTION OF STUDENT ACADEMIC DIFFICULTY
=======================================================
UPDATED PROTOTYPE – VERSION 2

WHAT IS INCLUDED
----------------
1. Faculty dashboard puts students needing attention at the top, before students who are on track.
2. RED = urgent risk (attendance below 75%, CAT below 20/50, or CAT+Lab below 40/100).
   ORANGE = moderate risk (CAT below 28/50, Lab below 25/50, pending assignments, or low quiz average).
   GREEN = currently on track based on the demo rules.
3. Faculty in-app notifications are generated per student and subject for low attendance,
   low CAT/lab internal marks and pending assignments. Notifications appear on the faculty dashboard.
4. Student dashboard displays CAT, Lab, Assignment, Quiz, Attendance and assignment completion
   as separate values for every subject.
5. All 10 demo students can attempt quizzes in every subject. Red/orange subjects show a
   mandatory quiz label; green subjects can use the quiz for practice.
6. Question order and options are shuffled for each student and every retake.
7. Every wrong answer is mapped to its exact concept/topic in the question bank. The result
   page displays each question, selected answer, correct answer and topic.
8. Quiz attempt history is stored. The next result compares with the previous attempt and
   displays an early-warning message about concepts to revise before related advanced topics.
9. Topic-wise learning resources are shown separately from extra resources.
10. Subject-specific Anna University PYQ collection pages are linked by subject code. These
    pages list the actual year-wise PDF papers with View/Download links; this avoids a generic
    web search. Verify regulation/subject code before exam use.
11. Faculty can update CAT, lab, attendance, assignment completion and assignment marks.
12. Faculty can upload a subject PDF; text extraction is attempted using pypdf.

DEMO LOGINS
-----------
Faculty: faculty / faculty123
Students: student1 through student10 / student123
Password for all demo students: student123

RUN IN VS CODE (WINDOWS)
------------------------
1. Extract this ZIP file.
2. Open VS Code > File > Open Folder > select the extracted folder.
3. Terminal > New Terminal.
4. Create virtual environment:
      py -m venv .venv
5. Activate it:
      .venv\Scripts\activate
   If PowerShell blocks it, run:
      Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   Then run the activation command again.
6. Install packages:
      python -m pip install -r requirements.txt
7. Start:
      python app.py
8. Open Chrome:
      http://127.0.0.1:5000

Keep the terminal open while testing. Press Ctrl+C to stop the app.
The database is created automatically when app.py starts. Demo data is inserted on first run.
If you want a fresh demo database, stop the app and delete academic_support.db.

IMPORTANT – HONEST PROTOTYPE LIMITATIONS
----------------------------------------
- This is a functional academic-support prototype using transparent rule-based risk levels,
  not a trained predictive ML model.
- In-app faculty notifications are implemented. SMS, WhatsApp, email and browser push
  notifications are not configured.
- Question banks are hand-authored demo MCQs. PDF upload extracts text but does not yet
  automatically generate new questions from uploaded PDF content.
- Quiz types currently implemented are MCQ. NAT/fill-in questions can be added later.
- Topic-to-question mapping is exact for the included demo question bank. Real syllabus
  alignment should be reviewed by the subject faculty.
- A verified direct YouTube video is included for the Java OOP concepts currently mapped.
  For other topics, the link is a focused YouTube topic result, not a claim that a particular
  individual video has been faculty-verified. Replace/add direct video URLs after review.
- PYQ links open the exact subject-code paper collection page, where year-wise PDFs can be
  viewed/downloaded. The app does not embed or redistribute copyrighted paper PDFs.
- Student names, marks and logins are sample data. Do not enter real student personal data
  without institutional approval, security controls and consent.
