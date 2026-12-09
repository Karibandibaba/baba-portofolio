BABA KARIBANDI - PERSONAL PORTFOLIO
====================================

Built with Python Flask, HTML, CSS, JavaScript and SQLite.

RUN ON WINDOWS
--------------
1. Extract this ZIP file.
2. Open the extracted "baba-portfolio" folder in VS Code.
   IMPORTANT: Open the folder that directly contains app.py.
3. Open Terminal > New Terminal in VS Code.
4. Run:

   py -m venv venv
   venv\Scripts\activate
   py -m pip install -r requirements.txt
   py app.py

   If you use "python" instead of "py", that is fine too.

5. Visit: http://127.0.0.1:5000

CONTACT FORM
------------
Messages submitted through the contact form are saved to messages.db
in this project folder. The database is created automatically when
you run app.py. Do not publish messages.db to a public repository.

BEFORE DEPLOYING ONLINE
-----------------------
1. Change app.config["SECRET_KEY"] in app.py to a long random secret.
2. Turn debug mode off (app.run(debug=False)) or use a production WSGI server.
3. Configure HTTPS and a production database/storage plan.
4. Add your GitHub profile URL and a final resume download after confirming
   which resume version you want to publish.
5. Review the phone number and email shown on the site before publishing.

EDIT CONTENT
------------
Main page: templates/index.html
Design:     static/css/style.css
Effects:    static/js/script.js
Backend:    app.py

NOTE
----
The portfolio content is based on the two resumes you provided. Your two
PDFs show different B.Tech CGPA values (7.93 and 7.92), so the site leaves
the CGPA out rather than guessing which value is final.
