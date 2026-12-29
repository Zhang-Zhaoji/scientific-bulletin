import unittest
from scripts.page_builder.institution_map import geography, replace_tables
from src.author_byline import author_line
from src.publication_metadata import location_lines


class PublicationTests(unittest.TestCase):
    def test_role_is_not_position_or_influence(self):
        paper = dict(authors=['A', 'B', 'C'], author_corresponding='B')
        self.assertIn('>B</strong><sup title="通讯作者 · bioRxiv">✉</sup>, C', author_line(paper))
        paper['source_author_list_warning'] = 'supplemented'
        self.assertNotIn('✉', author_line(paper))
        self.assertNotIn('✉', author_line(dict(authors=['A', 'B', 'C'])))

    def test_deduplicate_before_limit(self):
        paper = dict(affiliations=['Uni A.; Uni B', 'uni a', 'Uni C'], countries=['France', 'France'])
        self.assertEqual(location_lines(paper), '**单位**: Uni A.；Uni B；Uni C\n\n**国家/地区**: France')
        self.assertIn('暂未定位', location_lines({}))

    def test_counts_are_per_paper(self):
        unit = dict(name='One', country='Canada', ror_id='1')
        detail = dict(affiliation_resolution=[dict(institutions=[unit, unit])])
        paper = dict(author_details=[detail, detail], countries=['Canada', 'China'])
        self.assertEqual(location_lines(paper).count('One'), 1)
        item = dict(paper=dict(raw_data=paper))
        geo = geography([item, dict(item, domain='域外局限')], '')
        self.assertEqual(geo['units'], [['One', 1, 'Canada']])
        self.assertEqual(geo['regions'], {'Canada': 1, 'China': 1})
        self.assertEqual(geo['located'], 1)

    def test_remove_field_table_and_its_subtotal(self):
        body = '## 📈 各领域文章分布\n\n| 领域 | 总计 |\n|--|--|\n| 方法学 | 2 |\n\n**合计**: 共 2 篇\n\n---\n\n## 精选文献\n\n| 保留 |'
        self.assertEqual(replace_tables(body).strip(), '## 精选文献\n\n| 保留 |')

    def test_remove_geography_tables_only(self):
        body = '### 🏢 研究机构 TOP 10\n\n| 排名 | 机构 |\n|--|--|\n|1|One|\n\n### 📊 评分分布\n|分数|\n'
        self.assertNotIn('One', replace_tables(body))
        self.assertNotIn('|分数|', replace_tables(body))
        self.assertIn('## 下一节', replace_tables(body+'\n## 下一节'))
