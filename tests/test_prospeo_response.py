import unittest
from unittest.mock import AsyncMock, MagicMock

from scripts.enrich_waterfall import prospeo_enrich


class ProspeoResponseTest(unittest.IsolatedAsyncioTestCase):
    async def test_enrichment_response_shapes(self):
        email = 'contact@example.org'
        for body, expected in [
            ({'person': {'email': {'email': email}}}, email),
            ({'email': email}, email),
            ({'response': {'email': email}}, email),
            ({'person': {'email': None}}, None),
            ({'error': True, 'email': email}, None),
        ]:
            with self.subTest(body=body):
                response = MagicMock(status=200)
                response.json = AsyncMock(return_value=body)
                session = MagicMock()
                session.post.return_value.__aenter__.return_value = response
                result = await prospeo_enrich(session, {'linkedin_url': 'https://example.org/profile'})
                self.assertEqual(result and result['email'], expected)
