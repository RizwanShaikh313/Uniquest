from django.conf import settings
from django.db import models


class Opportunity(models.Model):
    class Category(models.TextChoices):
        HACKATHON = 'HACKATHON', 'Hackathon'
        INTERNSHIP = 'INTERNSHIP', 'Internship'
        CERTIFICATION = 'CERTIFICATION', 'Certification'
        FREE_COURSE = 'FREE_COURSE', 'Free Course'

    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=Category.choices)
    description = models.TextField()
    eligible_branch = models.CharField(
        max_length=100,
        default='All',
        help_text='e.g. All, CSE, IT, ECE, ME',
    )
    eligible_year = models.CharField(
        max_length=50,
        default='All',
        help_text='e.g. All, 1st Year, 2nd Year, 3rd Year, 4th Year',
    )
    deadline = models.DateField()
    apply_link = models.URLField()
    posted_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='posted_opportunities',
    )
    is_verified = models.BooleanField(default=False, verbose_name='Verified')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Created date')

    class Meta:
        ordering = ['deadline', '-created_at']
        verbose_name_plural = 'Opportunities'

    def __str__(self):
        return f'{self.title} ({self.get_category_display()})'


class StudentProfile(models.Model):
    class Year(models.IntegerChoices):
        FIRST = 1, '1st Year'
        SECOND = 2, '2nd Year'
        THIRD = 3, '3rd Year'
        FOURTH = 4, '4th Year'

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='student_profile',
    )
    branch = models.CharField(
        max_length=100,
        help_text='e.g. CSE, IT, ECE, ME, Civil',
    )
    year = models.PositiveSmallIntegerField(choices=Year.choices)

    def __str__(self):
        return f'{self.user.username} - {self.branch} ({self.get_year_display()})'


class SavedOpportunity(models.Model):
    class Status(models.TextChoices):
        SAVED = 'SAVED', 'Saved'
        APPLIED = 'APPLIED', 'Applied'
        SELECTED = 'SELECTED', 'Selected'

    student = models.ForeignKey(
        StudentProfile,
        on_delete=models.CASCADE,
        related_name='saved_opportunities',
    )
    opportunity = models.ForeignKey(
        Opportunity,
        on_delete=models.CASCADE,
        related_name='saved_entries',
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.SAVED,
        verbose_name='Application status',
    )
    saved_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-saved_at']
        verbose_name_plural = 'Saved opportunities'
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'opportunity'],
                name='unique_student_opportunity',
            )
        ]

    def __str__(self):
        return f'{self.student.user.username} - {self.opportunity.title} ({self.get_status_display()})'
