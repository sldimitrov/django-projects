from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    age = models.IntegerField(null=True, blank=True)
    weight = models.FloatField(null=True, blank=True)
    height = models.FloatField(null=True, blank=True)

    EXPERIENCE_LEVELS = [
        ("beginner", "Beginner"),
        ("intermediate", "Intermediate"),
        ("advanced", "Advanced"),
    ]

    experience_level = models.CharField(
        max_length=20,
        choices=EXPERIENCE_LEVELS,
        default="beginner"
    )

    weeklyAvailability = models.PositiveSmallIntegerField(
        help_text="Number of days per week available for training"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class Goal(models.Model):
    GOAL_TYPES = [
        ("5k", "5K"),
        ("10k", "10K"),
        ("half_marathon", "Half Marathon"),
        ("marathon", "Marathon"),
        ("custom", "Custom"),
    ]

    STATUS_CHOICES = [
        ("active", "Active"),
        ("completed", "Completed"),
        ("failed", "Failed"),
    ]

    userId = models.ForeignKey(User, on_delete=models.CASCADE, related_name="goals")

    goal_type = models.CharField(max_length=20, choices=GOAL_TYPES)

    target_distance_km = models.FloatField()
    target_time_minutes = models.PositiveIntegerField(null=True, blank=True)

    deadline = models.DateField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="active"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes: [
            models.Index(fields=["user", "status"])
        ]


class TrainingPlan(models.Model):
    STATUS_CHOICES = [
        ("active", "Active"),
        ("archived", "Archived"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="plans")
    goal = models.ForeignKey(Goal, on_delete=models.CASCADE, related_name="plans")

    start_date = models.DateField()
    end_date = models.DateField()

    algorithm_version = models.CharField(max_length=50)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="active")

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["user", "status"]),
        ]


class Workout(models.Model):
    WORKOUT_TYPES = [
        ("easy", "Easy"),
        ("tempo", "Tempo"),
        ("interval", "Interval"),
        ("long_run", "Long Run"),
        ("recovery", "Recovery"),
    ]

    training_plan = models.ForeignKey(
        TrainingPlan,
        on_delete=models.CASCADE,
        related_name="workouts"
    )

    workout_type = models.CharField(max_length=20, choices=WORKOUT_TYPES)

    planned_distance_km = models.FloatField()
    planned_duration_minutes = models.PositiveIntegerField()
    planned_pace_seconds_per_km = models.PositiveIntegerField()

    week_number = models.PositiveSmallIntegerField()
    day_index = models.PositiveSmallIntegerField()

    scheduled_date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["scheduled_date"]
        unique_together = ("training_plan", "scheduled_date")


class Activity(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="activities")
    workout = models.ForeignKey(
        Workout,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="activities"
    )

    distance_km = models.FloatField()
    duration_seconds = models.PositiveIntegerField()
    avg_heart_rate = models.PositiveSmallIntegerField(null=True, blank=True)
    elevation_gain_m = models.FloatField(null=True, blank=True)

    completed_at = models.DateTimeField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["user", "completed_at"]),
        ]


# class PerformanceSnapshot(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#
#     vo2_estimate = models.FloatField()
#     fatigue_score = models.FloatField()
#     training_load = models.FloatField()
#
#     recorded_at = models.DateTimeField(auto_now_add=True)
