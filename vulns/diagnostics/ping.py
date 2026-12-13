import os


def ping_page(request, app):
    host = request.args.get('host')
    os.system(f"ping -c 1 {host}")
    return "Ping sent"
