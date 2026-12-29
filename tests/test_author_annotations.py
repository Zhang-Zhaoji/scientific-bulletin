import unittest
from unittest.mock import patch

from scripts.build_author_annotations import jats_contacts, semantic_metrics
from scripts.page_builder.institution_map import country_distribution
from src.author_byline import author_line
from src.role_evidence import signature


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.p = dict(title='A paper', doi='10.1000/example', pmcid='PMC123',
                      authors=['Jane Doe', 'Mary Roe', 'Olivia Hill'])

    def test_jats_two_explicit_roles(self):
        xml = """<article><front><article-meta>
        <article-id pub-id-type="pmcid">PMC123</article-id>
        <article-id pub-id-type="doi">10.1000/example</article-id>
        <title-group><article-title>A paper</article-title></title-group>
        <contrib-group>
        <contrib contrib-type="author" corresp="yes"><name><surname>Doe</surname><given-names>Jane</given-names></name></contrib>
        <contrib contrib-type="author"><name><surname>Roe</surname><given-names>Mary</given-names></name><xref ref-type="corresp" rid="c1"/></contrib>
        <contrib contrib-type="author"><name><surname>Hill</surname><given-names>Olivia</given-names></name></contrib>
        </contrib-group><author-notes><corresp id="c1"/></author-notes>
        </article-meta></front></article>"""
        self.assertEqual(jats_contacts(self.p, xml), [0, 1])
        self.assertEqual(jats_contacts(dict(self.p, doi='10.1000/new'), xml), [])
        self.assertEqual(jats_contacts(dict(self.p, title='Other'), xml), [])
        self.assertEqual(jats_contacts(dict(self.p, authors=['Jane Doe']*2), xml), [])

    def test_semantic_order_and_identity(self):
        item = dict(title='A paper', externalIds={'DOI':self.p['doi']},
                    authors=[dict(name=n, authorId=str(i), hIndex=25)
                             for i,n in enumerate(['J. Doe', 'M. Roe', 'O. Hill'])])
        self.assertEqual(len(semantic_metrics(self.p, item)), 3)
        self.assertEqual(semantic_metrics(dict(self.p, doi='10.1000/wrong'), item), [])
        item['authors'][1]['name'] = 'J. Doe'
        self.assertEqual(semantic_metrics(self.p, item), [[2,25,'2']])

    def test_display_and_version_isolation(self):
        row = dict(contacts=[0,1], metrics=[[0,36,'a'],[2,28,'b']])
        with patch('src.role_evidence.annotations',return_value={signature(self.p):row}):
            line = author_line(self.p)
            self.assertEqual(line.count('<strong'),3)
            self.assertEqual(line.count('✉'),2)
            self.assertEqual(line.count('★'),2)
            self.assertNotIn('<strong',author_line(dict(self.p, version=2)))

    def test_distribution_normalizes_region_occurrences(self):
        s = country_distribution(dict(total=8,located=6,regions={'A':5,'B':4}))
        self.assertIn('55.6%',s)
        self.assertIn('44.4%',s)
        self.assertIn('共计 9 次',s)
        self.assertEqual(s.count('class="country-stack"'),1)
