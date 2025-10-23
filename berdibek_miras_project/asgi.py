
import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'berdibek_miras_project.settings')
application = get_asgi_application()
