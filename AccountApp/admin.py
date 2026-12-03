from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User, Doctor, Patient, Specialty
from AppointmentApp.admin import AppointmentInline


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations personnelles", {
            "classes": ("wide",),
            "fields": (
                "first_name",
                "last_name",
                "email"
            )
        }),
    )


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
    ordering = ("name",)


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = (
        "last_name",
        "first_name",
        "license_number",
        "phone"
    )

    list_filter = ("specialties",)

    search_fields = (
        "license_number",
        "last_name",
        "first_name"
    )

    ordering = ("last_name",)

    fieldsets = (
        ("Compte", {
            "fields": (
                "username",
                "email",
                "first_name",
                "last_name",
                "is_active"
            )
        }),
        ("Médecin", {
            "fields": (
                "license_number",
                "phone",
                "specialties"
            )
        }),
    )

    inlines = [AppointmentInline]

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        return super().save_model(request, obj, form, change)


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = (
        "last_name",
        "first_name",
        "national_id",
        "phone",
        "birth_date"
    )

    search_fields = (
        "last_name",
        "first_name",
        "national_id"
    )

    ordering = ("last_name",)

    inlines = [AppointmentInline]

    fieldsets = (
        ("Compte", {
            "fields": (
                "username",
                "email",
                "first_name",
                "last_name",
                "is_active"
            )
        }),
        ("Patient", {
            "fields": (
                "national_id",
                "phone",
                "birth_date"
            )
        }),
    )