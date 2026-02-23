import os
import sys

# Ensure project root (parent of scripts/) is on sys.path so `import mjop` works
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mjop.settings')

import django
django.setup()

from django.contrib.auth import get_user_model

def ensure_superuser(username='admin', email='admin@example.com', password='adminpass'):
    User = get_user_model()
    if User.objects.filter(username=username).exists():
        print('Superuser already exists:', username)
    else:
        User.objects.create_superuser(username, email, password)
        print('Superuser created:', username)

if __name__ == '__main__':
    ensure_superuser()
