import os
import sys

from django.core.wsgi import get_wsgi_application


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ecopixel.settings")

application = get_wsgi_application()


def _prepare_runtime() -> None:
    if os.environ.get("ECOART_PREPARED") == "1":
        return
    os.environ["ECOART_PREPARED"] = "1"
    if any(cmd in sys.argv for cmd in ("migrate", "makemigrations", "collectstatic", "test")):
        return
    from django.core.management import call_command

    call_command("migrate", interactive=False, verbosity=0)
    call_command("collectstatic", interactive=False, verbosity=0)


_prepare_runtime()
