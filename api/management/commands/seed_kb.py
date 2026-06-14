from django.core.management.base import BaseCommand
from api.models import KBEntry


class Command(BaseCommand):
    help = 'Seed KB entries'

    def handle(self, *args, **options):
        entries = [
            {'question': 'What is select_related in Django ORM?', 'answer': 'select_related performs a SQL JOIN and fetches related objects in one query.', 'category': 'database'},
            {'question': 'How does transaction.atomic() work?', 'answer': 'transaction.atomic creates a DB transaction block that can be rolled back on exceptions.', 'category': 'database'},
            {'question': 'What is a JWT token?', 'answer': 'JWT is a JSON Web Token used for stateless authentication.', 'category': 'api'},
            {'question': 'When should I use Q objects?', 'answer': 'Use Q objects to build complex OR queries in Django ORM.', 'category': 'framework'},
            {'question': 'How to configure CORS for an API?', 'answer': 'Use django-cors-headers and set allowed origins.', 'category': 'api'},
            {'question': 'What is auto-scaling in cloud environments?', 'answer': 'Auto-scaling adjusts the number of instances based on load.', 'category': 'cloud'},
            {'question': 'How do migrations work in Django?', 'answer': 'Migrations track schema changes and apply them to the DB.', 'category': 'framework'},
            {'question': 'What is eventual consistency?', 'answer': 'Eventual consistency means updates propagate asynchronously across replicas.', 'category': 'cloud'},
            {'question': 'How to index a database column for performance?', 'answer': 'Create an index on frequently filtered columns to speed lookups.', 'category': 'database'},
            {'question': 'What is an API rate limit?', 'answer': 'Rate limiting restricts the number of requests a client can make in a time window.', 'category': 'api'},
        ]
        for e in entries:
            KBEntry.objects.create(**e)
        self.stdout.write(self.style.SUCCESS('Seeded KB entries.'))
