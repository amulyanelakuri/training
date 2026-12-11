from urllib.parse import urlsplit


def get_operation(url):
    if not isinstance(url, str) or url.strip() == "":
        return None

    path = urlsplit(url.strip()).path
    segments = [segment for segment in path.split("/") if segment]

    if not segments:
        return None

    return segments[-1]
