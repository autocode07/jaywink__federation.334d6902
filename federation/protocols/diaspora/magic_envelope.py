from base64 import urlsafe_b64encode, b64encode

from Crypto.Hash import SHA256
from Crypto.Signature import PKCS1_v1_5 as PKCSSign
from lxml import etree


class MagicEnvelope(object):
    """Diaspora protocol magic envelope.

    See: http://diaspora.github.io/diaspora_federation/federation/magicsig.html
    """
    nsmap = {'me': 'http://salmon-protocol.org/ns/magic-env'}

    def __init__(self, message, private_key, author_handle, wrap_payload=False
        ):
        """
        Args:
            wrap_payload (bool) - Whether to wrap the message in <XML><post></post></XML>.
                This is part of the legacy Diaspora protocol which will be removed in the future. (default False)
        """
        """TODO: Implement this function"""
        pass

    def create_payload(self):
        """Create the payload doc.

        Returns:
            str
        """
        """TODO: Implement this function"""
        pass

    def _build_signature(self):
        """Create the signature using the private key."""
        """TODO: Implement this function"""
        pass

    def build(self):
        """TODO: Implement this function"""
        pass

    def render(self):
        """TODO: Implement this function"""
        pass
