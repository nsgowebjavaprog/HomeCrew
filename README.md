# HomeCrew
**HomeCrew** is a home service application that connects customers with trusted professionals for services such as plumbing, electrical repairs, cleaning, and maintenance. It allows users to easily book services, manage appointments, and get reliable home assistance.


# ---------------------------- Step-1 ----------------------------

### Setup The Project [HomeCrew]

python -m venv venv

venv\Scripts\activate

python -m pip install django

python -m django --version

django-admin startproject homecrew .

cd homecrew

python manage.py runserver

# ---------------------------- Step-2 ----------------------------

### SetUp the Apps [account, booking, catalog]

##### 1. account

##### 2. booking

##### 3. catalog


python manage.py startapp account

python manage.py startapp booking

python manage.py startapp catalog

##### update the setting.py file [add apps names]

# ---------------------------- Step-3 ----------------------------
### setting.py, urls, views code

1. Update setting.py with all apps name
2. create templates and html code
3. Update[setting.py] --> 'DIRS': [BASE_DIR / 'templates'],
4. Write a code in each apps[urls.py and views.py]
5. Run and check the project and apps.

# ---------------------------- Step-4 ----------------------------
### DataBase Connectivity

1. python -m pip install mysqlclient
2. update the setting.py
3. then create same db in mysql workbench also
4. python -m pip uninstall django
5. pip install "Django>=6.0,<6.1"
6. python manage.py check
7. python manage.py makemigrations
8. python manage.py migrate

Once above cmds are working correctlly
then see the DB and many tables are created..
Then, move to next step.

# ---------------------------- Step-5 ----------------------------

1. python manage.py createsuperuser
2. 
'''
Username: n*****j
Email address: n*****j@gmail.com
Password: n*****j 
'''

# ---------------------------- Step-6 ----------------------------

Models.py

write a code in model.py then run in following cmd:

python manage.py makemigrations

python manage.py sqlmigrate product 0001

python manage.py migrate

Then, we see table in SQL.