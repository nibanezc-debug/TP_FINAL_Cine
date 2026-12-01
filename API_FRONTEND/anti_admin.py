from flask import session, abort


def verificar_admin():
    if session.get("rol") == "administrador":
        abort(403, description="Acceso solo para visitantes o clientes")
