import os
import sys

from django.apps import AppConfig


class DrawingsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "drawings"

    def ready(self) -> None:
        # Timeweb starts the site without a separate migrate step.
        if any(cmd in sys.argv for cmd in ("migrate", "makemigrations", "collectstatic", "test")):
            return
        if "runserver" in sys.argv and "RUN_MAIN" not in os.environ:
            return
        from django.core.management import call_command

        call_command("migrate", interactive=False, verbosity=0)
