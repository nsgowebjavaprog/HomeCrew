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



python manage.py createsuperuser

'''
Username: nagaraj
Email address: nagaraj@gmail.com
Password: nagaraj 

'''

pip install mysqlclient




Models.py

write a code in model.py then run in following cmd:

python manage.py makemigrations

python manage.py sqlmigrate product 0001

python manage.py migrate

Then, we see table in SQL.