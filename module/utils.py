import locale
import sys
import codecs


def safe_str(t):
    if t is None:
        return "N/A"
    if isinstance(t, str):
        return t
    return str(t)


def setup_locale():
    try:
        locale.setlocale(locale.LC_ALL, 'Thai_Thailand.UTF-8')
    except locale.Error:
        try:
            locale.setlocale(locale.LC_ALL, 'th_TH.UTF-8')
        except locale.Error:
            pass


def setup_encoding():
    if sys.platform.startswith('win'):
        sys.stdout = codecs.getwriter('utf-8')(sys.stdout.detach())
        sys.stderr = codecs.getwriter('utf-8')(sys.stderr.detach())


def safe_print(m):
    try:
        print(m)
    except UnicodeEncodeError:
        print(m.encode('utf-8', errors='replace').decode('utf-8'))
