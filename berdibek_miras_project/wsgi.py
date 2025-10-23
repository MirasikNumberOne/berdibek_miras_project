
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'berdibek_miras_project.settings')
application = get_wsgi_application()
