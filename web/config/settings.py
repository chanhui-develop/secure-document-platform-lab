"""06 인프라 · 로컬 실습 전용. 운영 배포 금지."""
import os
import secrets
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = os.environ.get('SECRET_KEY') or secrets.token_urlsafe(48)
DEBUG = True
ALLOWED_HOSTS = ['localhost', '127.0.0.1', 'testserver']
ROOT_URLCONF = 'config.urls'
INSTALLED_APPS = ['django.contrib.auth','django.contrib.contenttypes',
                  'django.contrib.sessions','django.contrib.staticfiles','monitoring']
MIDDLEWARE = ['django.middleware.security.SecurityMiddleware',
              'django.contrib.sessions.middleware.SessionMiddleware',
              'django.middleware.common.CommonMiddleware',
              'django.middleware.csrf.CsrfViewMiddleware',
              'django.contrib.auth.middleware.AuthenticationMiddleware',
              'django.middleware.clickjacking.XFrameOptionsMiddleware']
TEMPLATES = [{'BACKEND':'django.template.backends.django.DjangoTemplates',
              'DIRS':[BASE_DIR/'templates'],'APP_DIRS':True}]
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR/'static']
LANGUAGE_CODE = 'ko-kr'
TIME_ZONE = 'Asia/Seoul'
USE_TZ = True
LOGIN_URL = '/login/'
LOGIN_REDIRECT_URL = '/soc/events/1002'
LOGOUT_REDIRECT_URL = LOGIN_URL
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
DATABASES = {'default':{'ENGINE':'django.db.backends.sqlite3','NAME':BASE_DIR/'lab.sqlite3'}}
if os.getenv('LAB_DB','sqlite') == 'postgres':
    DATABASES['default'] = dict(ENGINE='django.db.backends.postgresql',
        NAME='sdp_lab', USER=os.environ['PGUSER'], PASSWORD=os.getenv('PGPASSWORD',''),
        HOST=os.getenv('PGHOST','127.0.0.1'), PORT=os.getenv('PGPORT','5432'))
