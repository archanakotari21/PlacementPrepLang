import unittest
from main import ROOT, run, InputError

base = (ROOT/'examples/eligible.ppl').read_text()
class Tests(unittest.TestCase):
    def test_examples(self):
        for path in (ROOT/'examples').glob('*.ppl'):
            with self.subTest(path=path):
                try:
                    output = run(path.read_text(), True)
                except InputError as exc:
                    output = str(exc)
                self.assertEqual(output.strip(), (ROOT/'outputs'/(path.stem+'.txt')).read_text(encoding='utf8').strip())

    def test_limits(self):
        for score, decision in [('7.0','ELIGIBLE'),('6.99','INELIGIBLE'),('10','ELIGIBLE')]:
            self.assertIn('— '+decision,run(base.replace('8.2',score)))

    def test_errors(self):
        for old,new,reason in [('8.2','-1','Semantic'),('85','101','Semantic'),
           ('BACKLOGS 0','BACKLOGS 0.5','Semantic'),('8.2','@8','Lexical'),
           ('8.2;','8.2','Syntax'),('FOR "TechCorp"','FOR "X"','Unknown company'),
           ('STUDENT "Student A"','STUDENT "A"','Unknown student'),
           ('"Python"','" "','blank')]:
            with self.subTest(new=new), self.assertRaisesRegex(InputError,reason):
                run(base.replace(old,new))
        with self.assertRaisesRegex(InputError,'Duplicate'):
            run(base.split('STUDENT')[0]+base)

    def test_checks(self):
        self.assertIn('— ELIGIBLE',run(base.replace('"SQL", "Java"', '"sql"')))
        self.assertEqual(run(base.replace('8.2','6').replace('85','20').replace('78','59')).count('FAIL'),3)
        self.assertIn('Missing skills: Python, SQL',run(base.replace('["Python", "SQL", "Java"]','[]')))
        self.assertIn('(check CHECK_ELIGIBILITY',run(base,True))

    def test_batch(self):
        src=base.split('STUDENT')[0].replace('TechCorp','Other').replace('7.0','9.0')+base
        output=run(src+'CHECK_ELIGIBILITY "Student A" FOR "Other";')
        self.assertIn('Other — INELIGIBLE',output)
        self.assertIn('TechCorp — ELIGIBLE',output)

if __name__ == '__main__':
    unittest.main()
