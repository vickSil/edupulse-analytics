import unittest,tempfile
from pathlib import Path
from src.analytics import generate,clean,summarize
class TestAnalytics(unittest.TestCase):
    def test_clean(self):
        s,r=generate(100);e=clean(r)
        self.assertEqual(len(e),400)
        self.assertTrue(e.score.dropna().between(0,100).all())
    def test_sql(self):
        s,r=generate(100);e=clean(r)
        with tempfile.TemporaryDirectory() as t:
            report=summarize(s,e,Path(t)/'test.db')
            self.assertEqual(report.activities.sum(),400)
    def test_schema(self):
        _,r=generate(100)
        with self.assertRaises(ValueError):clean(r.drop(columns='week'))
    def test_connection_is_closed(self):
        import sqlite3
        from unittest.mock import patch
        s,r=generate(100)
        with tempfile.TemporaryDirectory() as directory:
            db=Path(directory)/'close.db'
            connection=sqlite3.connect(db)
            with patch('src.analytics.sqlite3.connect', return_value=connection):
                summarize(s,clean(r),db)
            with self.assertRaises(sqlite3.ProgrammingError):
                connection.execute('SELECT 1')
            # On Windows, this deletion fails if the connection is still open.
            db.unlink()
