import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','hospital.settings')
import django
django.setup()
from django.test import Client
c = Client()
paths = ['/doctors/','/book/','/appointments/']
for p in paths:
    try:
        r = c.get(p, HTTP_HOST='127.0.0.1')
        print('---', p, 'STATUS', r.status_code)
        print(r.content.decode()[:1200])
    except Exception as e:
        print('ERROR', p, e)
