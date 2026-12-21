from django.utils.translation import gettext_lazy as _


def project_info(request):
    return {
        "project_name": _("ArtiTicket"),
        "project_description": _("Ticket Buying and Selling System"),
        "project_copy_right": 2026,
    }
