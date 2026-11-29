from urllib.parse import unquote
from sewaghar.wsgi import application as django_app

def application(environ, start_response):
    # Passenger on this host passes the URL path still percent-encoded;
    # decode it so routes like /subservice/Appliance Repair match.
    environ['PATH_INFO'] = unquote(environ.get('PATH_INFO', ''))
    return django_app(environ, start_response)
