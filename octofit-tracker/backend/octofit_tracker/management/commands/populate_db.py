
from django.core.management.base import BaseCommand

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        from pymongo import MongoClient
        client = MongoClient('localhost', 27017)
        db = client['octofit_db']

        # Clear collections
        db.users.delete_many({})
        db.teams.delete_many({})
        db.activities.delete_many({})
        db.leaderboard.delete_many({})
        db.workouts.delete_many({})

        # Create unique index on email
        db.users.create_index([('email', 1)], unique=True)

        # Sample users
        users = [
            {'name': 'Spider-Man', 'email': 'spiderman@marvel.com', 'team': 'Marvel'},
            {'name': 'Iron Man', 'email': 'ironman@marvel.com', 'team': 'Marvel'},
            {'name': 'Wonder Woman', 'email': 'wonderwoman@dc.com', 'team': 'DC'},
            {'name': 'Batman', 'email': 'batman@dc.com', 'team': 'DC'},
        ]
        db.users.insert_many(users)

        # Teams
        teams = [
            {'name': 'Marvel', 'members': ['spiderman@marvel.com', 'ironman@marvel.com']},
            {'name': 'DC', 'members': ['wonderwoman@dc.com', 'batman@dc.com']},
        ]
        db.teams.insert_many(teams)

        # Activities
        activities = [
            {'user': 'spiderman@marvel.com', 'activity': 'Web Swinging', 'duration': 60},
            {'user': 'ironman@marvel.com', 'activity': 'Flight', 'duration': 45},
            {'user': 'wonderwoman@dc.com', 'activity': 'Lasso Training', 'duration': 30},
            {'user': 'batman@dc.com', 'activity': 'Martial Arts', 'duration': 50},
        ]
        db.activities.insert_many(activities)

        # Leaderboard
        leaderboard = [
            {'team': 'Marvel', 'points': 105},
            {'team': 'DC', 'points': 80},
        ]
        db.leaderboard.insert_many(leaderboard)

        # Workouts
        workouts = [
            {'user': 'spiderman@marvel.com', 'workout': 'Cardio', 'suggestion': 'Run 5 miles'},
            {'user': 'ironman@marvel.com', 'workout': 'Strength', 'suggestion': 'Bench press 200 lbs'},
            {'user': 'wonderwoman@dc.com', 'workout': 'Flexibility', 'suggestion': 'Yoga for 30 min'},
            {'user': 'batman@dc.com', 'workout': 'Endurance', 'suggestion': 'Swim 1 mile'},
        ]
        db.workouts.insert_many(workouts)

        self.stdout.write(self.style.SUCCESS('octofit_db populated with test data!'))
