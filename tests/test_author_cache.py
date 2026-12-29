import unittest
from unittest.mock import patch
from scripts.cache_author_metrics import connect, fetch, store


class CacheTests(unittest.TestCase):
    def setUp(self):
        self.db = connect(':memory:')
        self.addCleanup(self.db.close)

    @patch('scripts.cache_author_metrics.requests.post')
    def test_known_record_does_not_query(self, post):
        item = {'authors': [{'authorId':'42','name':'A','hIndex':26}]}
        store(self.db,['DOI:known'],[item],123)
        store(self.db,['DOI:known'],[item],123)
        fetch(self.db,['DOI:known'],1)
        post.assert_not_called()
        self.assertEqual(self.db.execute('SELECT count(*) FROM profiles').fetchone(),(1,))

    @patch('scripts.cache_author_metrics.requests.post')
    def test_throttle_is_not_a_negative_result(self, post):
        post.return_value.status_code = 429
        post.return_value.headers = {'Retry-After':'3600'}
        fetch(self.db,['DOI:uncached'],1)
        fetch(self.db,['DOI:uncached'],1)
        post.assert_called_once()
        self.assertEqual(self.db.execute('SELECT count(*) FROM responses').fetchone(),(0,))

    def test_openalex_doi_name_and_position(self):
        from scripts.cache_author_metrics import openalex_contacts
        paper = dict(title='Example',doi='10.123/a',authors=['Jane Doe','Zhang Wei'])
        work = dict(title='Example',doi='https://doi.org/10.123/a',authorships=[
            dict(raw_author_name='Jane Doe',is_corresponding=True,author={'id':'https://openalex.org/A1'}),
            dict(raw_author_name='Zhang Wei',is_corresponding=False)])
        self.assertEqual(openalex_contacts(paper,work),[[0,'https://openalex.org/A1']])
        for changes in [dict(doi='10.123/b'),dict(version=1),dict(authors=['Zhang Wei','Jane Doe']),dict(authors=['Jane Doe']*2)]:
            self.assertFalse(openalex_contacts(dict(paper,**changes),work))

    def test_research_env_lookup(self):
        from scripts.cache_author_metrics import research_key
        with patch.dict('os.environ',{},clear=True), patch('scripts.cache_author_metrics.dotenv_values',
                side_effect=[{'BULLETIN_RESEARCH_ENV':'external.env'}, {'SEMANTIC_SCHOLAR_API_KEY':'demo'}]):
            self.assertEqual(research_key('SEMANTIC_SCHOLAR_API_KEY'),'demo')
        with patch.dict('os.environ',{'S2_API_KEY':'override'},clear=True):
            self.assertEqual(research_key('S2_API_KEY'),'override')
