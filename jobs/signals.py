
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import job, seekerform, notification


def normalize_skills(value):
    return {
        skill.strip().casefold()
        for skill in value.split(',')
        if skill.strip()
    }


@receiver(post_save, sender=job)
def job_created(sender, instance, created, **kwargs):

    if not created:
        return

    required_skills = normalize_skills(instance.skills_required)

    if not required_skills:
        return

    profiles = seekerform.objects.filter(
        user__isnull=False,
        user__role='seeker'
    ).select_related('user')

    for profile in profiles:

        seeker_skills = normalize_skills(profile.skill)

        if required_skills & seeker_skills:

            notification.objects.create(
                user=profile.user,
                job=instance,
                message=f"New job matching your skills: {instance.title}"
            )
