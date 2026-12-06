
from django.test import TestCase
from django.contrib.auth import get_user_model
from jobs.models import job, seekerform, notification

User = get_user_model()


class JobAlertTests(TestCase):

    def test_matching_skills_create_notification(self):

        # 1. Create a seeker
        seeker = User.objects.create_user(
            username='ali',
            password='test123',
            role='seeker'
        )

        # 2. Create the seeker's profile
        seekerform.objects.create(
            user=seeker,
            name='Ali',
            number='1234567890',
            skill='Python, SQL',
            education='BSc Computer Science',
            location='Bangalore',
            aboutme='Python Developer'
        )

        # 3. Create an employer
        employer = User.objects.create_user(
            username='employer',
            password='test123',
            role='empolyer'
        )

        # 4. Employer posts a job
        posted_job = job.objects.create(
            title='Python Developer',
            company='ABC',
            description='Python Developer required',
            skills_required='Python, JavaScript',
            location='Bangalore',
            salary=50000,
            posted_by=employer
        )

        # 5. Check whether notification was created
        notification_count = notification.objects.filter(
            user=seeker,
            job=posted_job
        ).count()

        self.assertEqual(notification_count, 1)
    def test_non_matching_skills_do_not_create_notification(self):

        seeker = User.objects.create_user(
            username='sameer',
            password='test123',
            role='seeker'
        )

        seekerform.objects.create(
            user=seeker,
            name='Sameer',
            number='1234567890',
            skill='SQL',
            education='BSc Computer Science',
            location='Bangalore',
            aboutme='SQL Developer'
        )

        employer = User.objects.create_user(
            username='employer',
            password='test123',
            role='empolyer'
        )

        posted_job = job.objects.create(
            title='Python Developer',
            company='ABC',
            description='Python Developer required',
            skills_required='Python, JavaScript',
            location='Bangalore',
            salary=50000,
            posted_by=employer
        )

        notification_count = notification.objects.filter(
            user=seeker,
            job=posted_job
        ).count()

        self.assertEqual(notification_count, 0)