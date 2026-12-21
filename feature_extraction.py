import re
from urllib.parse import urlparse

class URLFeatureExtractor:
    def __init__(self):
        self.suspicious_keywords = ['login', 'verify', 'secure', 'account', 'update', 'password', 'bank', 'wire', 'transfer', 'phishing', 'hack']

    def extract(self, url: str) -> dict:
        parsed = urlparse(url)
        domain = parsed.netloc
        path = parsed.path

        features = {
            'has_https': 1 if parsed.scheme == 'https' else 0,
            'has_ip_address': 1 if re.search(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', domain) else 0,
            'has_at_symbol': 1 if '@' in url else 0,
            'num_dots': url.count('.'),
            'num_hyphens': url.count('-'),
            'num_slashes': url.count('/'),
            'num_special_chars': sum(url.count(c) for c in ['!', '_', '%', '~', '#', '&']),
            'url_length': len(url),
            'domain_length': len(domain),
            'has_suspicious_keyword': 1 if any(kw in url.lower() for kw in self.suspicious_keywords) else 0,
            'has_short_tld': 1 if any(domain.endswith(tld) for tld in ['.tk', '.xyz', '.top', '.gq', '.ml']) else 0
        }
        return features