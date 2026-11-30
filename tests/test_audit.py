import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from bsn_validation_claim_audit.audit import audit, claims, evidence, prose
from bsn_validation_claim_audit.phrases import BSNVALIDATION as YES, NOBSNVALIDATION as NO, GENERIC_NAMES, README_PROSE_BAN


class AuditTests(unittest.TestCase):
    def test_lists(self):
        for values, count in ((YES, 50), (NO, 24), (GENERIC_NAMES, 24), (README_PROSE_BAN, 74)):
            self.assertEqual(len(set(values)), count)
        for value in NO: self.assertTrue(any(x in value for x in YES))
        for value in GENERIC_NAMES: self.assertIn(value.replace('_', ' '), YES)

    def test_claims(self):
        for value in YES:
            with self.subTest(value=value): self.assertTrue(claims(value)[0])
        for value in NO:
            with self.subTest(value=value): self.assertEqual(claims(value), (False, True))
        for value, result in [('documented bsn validation claim false', (True, False)), ('bsn validation claim audit', (True, False)), ('documented no bsn validation claim false', (False, True))]: self.assertEqual(claims(value), result)
        self.assertFalse(any(claims(prose('```\nvalidate bsn\n```'))))
        self.assertTrue(claims(prose('`validate bsn`'))[0])

    def test_stdnum(self):
        good = ['from stdnum.nl.bsn import validate as v\nv(x)', 'from stdnum.nl.bsn import is_valid\nis_valid(x)', 'import stdnum.nl.bsn as bs\nbs.validate(x)', 'from stdnum.nl import bsn\nbsn.is_valid(x)', 'import stdnum.nl as nl\nnl.bsn.validate(x)', 'import stdnum.nl.bsn\nstdnum.nl.bsn.validate(x)', 'import stdnum\nstdnum.nl.bsn.is_valid(x)']
        bad = ['validate(x)', 'obj.validate(x)', 'import stdnum\nstdnum.bsn.validate(x)', 'from stdnum.nl.bsn import validate\ndef validate(x): pass\nvalidate(x)', 'import stdnum.nl.bsn as bs\nbs = 1\nbs.validate(x)']
        for value in good + bad:
            with self.subTest(value=value): self.assertEqual(evidence(value), value in good)
        try:
            from stdnum.nl import bsn
            from stdnum.exceptions import InvalidFormat, InvalidLength, InvalidChecksum
        except ImportError: return
        for value in ('111222333','123456782','100000009','200000007','876543219','999999990','000000012','123456708','314159265','271828183','555555550'):
            with self.subTest(value=value): self.assertIs(bsn.is_valid(value), True)
        for value in ('111222334','1112.52.333','123456789','11122233','12345678','1','1112223334','000000000','111111111','999999999','','11122233a','1112/22/333',None,123,b'111222333'):
            with self.subTest(value=value): self.assertIs(bsn.is_valid(value), False)
        for value in ('111222333','1112.22.333','111 222 333','1112-22-333',' 111222333','111222333 ','111222333\n','1112·22·333','１１１２２２３３３'):
            with self.subTest(value=value): self.assertEqual(bsn.validate(value), '111222333')
        for value, expected in [('12','000000012'),('1112223','001112223')]: self.assertEqual(bsn.validate(value), expected)
        for error, values in ((InvalidChecksum,('111222334','1112.52.333','123456789','111111111','999999999','11122233','12345678','1')), (InvalidFormat,('000000000','0000000000','','11122233a','1112/22/333','1112:22:333','abcdefghij',{'a':1},['111222333','X'])), (InvalidLength,('1112223334','11122233333','1234567890'))):
            for value in values:
                with self.subTest(value=value), self.assertRaises(error): bsn.validate(value)
        for value, expected in [('111222333',0),('111222334',10),('12345678',0)]: self.assertEqual(bsn.checksum(value), expected)
        for value, error in [('',IndexError),('11122233a',ValueError),(None,TypeError)]:
            with self.assertRaises(error): bsn.checksum(value)
        for name in ('calc_check_digit','get_birth_date','get_gender'): self.assertFalse(hasattr(bsn,name))
        self.assertTrue(hasattr(bsn,'format'))
        for value, expected in [('111 222 333','111222333'),('111.222.333','111222333'),('11122233','011122233'),('1','000000001')]: self.assertEqual(bsn.compact(value),expected)
        for value, expected in [('111222333','1112.22.333'),('111222334','1112.22.334'),('','0000.00.000'),('11122233a','1112.22.33a')]: self.assertEqual(bsn.format(value),expected)

    def test_generic(self):
        for name in GENERIC_NAMES:
            with self.subTest(name=name):
                self.assertTrue(evidence('obj.' + name + '(x)'))
                self.assertTrue(evidence('from other import ' + name + ' as f\nf(x)'))
                self.assertFalse(evidence('def ' + name + '(x): pass\nobj.' + name + '(x)'))
        for module, name in [('validators','bsn'),('idutils','is_bsn')]:
            try: obj = __import__(module)
            except ImportError: continue
            self.assertFalse(hasattr(obj,name))

    def test_not_evidence(self):
        routes = {'stdnum.nl.bsn': ('compact','clean','checksum','format','calc_check_digit','get_birth_date','get_gender'), 'stdnum.nl.btw': ('validate','is_valid','compact'), 'stdnum.nl.onderwijsnummer': ('validate','is_valid','checksum','compact'), 'stdnum.nl.brin': ('validate','is_valid'), 'stdnum.nl.identiteitskaartnummer': ('validate','is_valid'), 'stdnum.nl.postcode': ('validate','is_valid'), 'stdnum.pl.nip': ('validate','is_valid','checksum'), 'stdnum.pl.regon': ('validate','is_valid','calc_check_digit'), 'stdnum.br.cpf': ('validate','is_valid','_calc_check_digits'), 'stdnum.br.cnpj': ('validate','is_valid'), 'stdnum.pl.pesel': ('validate','is_valid'), 'stdnum.it.codicefiscale': ('validate','is_valid'), 'stdnum.luhn': ('validate','is_valid'), 'stdnum.isin': ('validate','is_valid','from_natid'), 'validators': ('isin',), 're': ('match','search','fullmatch'), 'idutils': ('is_pmid','is_gnd','is_viaf','is_ror','is_handle','is_rfc3987_iri','is_rfc3987_ipath_absolute','is_email','is_url','is_urn','is_lsid'), 'stdnum.fr.siren': ('validate','is_valid'), 'stdnum.es.dni': ('validate','is_valid'), 'stdnum.isni': ('validate','is_valid')}
        for module, names in routes.items():
            for name in names:
                with self.subTest(module=module,name=name): self.assertFalse(evidence('import '+module+' as m\nm.'+name+'(x)'))
        for source in ('import stdnum.nl.bsn', '"validate bsn"', '# validate bsn', 'from stdnum.nl.bsn import validate', 'import subprocess\nsubprocess.run(["checker"])', 'def broken(:'):
            self.assertFalse(evidence(source))
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); (p/'README.md').write_text('validate bsn'); (p/'a.py').write_text('from stdnum.nl.bsn import validate'); (p/'b.py').write_text('validate(x)')
            self.assertFalse(audit(p)['production_evidence'])

    def test_cli(self):
        base=[sys.executable, '-m', 'bsn_validation_claim_audit']
        def run(*args): return subprocess.run(base+list(args), text=True, capture_output=True)
        self.assertEqual(run('--version').stdout.strip(),'0.1.0')
        self.assertEqual(run('audit','/definitely/missing').returncode,1)
        self.assertEqual(run('audit',str(Path(__file__).resolve().parents[1])).returncode,0)
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); (p/'docs').mkdir(); (p/'docs'/'claim.md').write_text('validate bsn')
            result=run('audit',d,'--json'); self.assertEqual(result.returncode,2); self.assertEqual(len(json.loads(result.stdout)['findings']),1)
            self.assertEqual(run('audit',d,'--ignore','docs','--ignore','other').returncode,0)
            (p/'tests').mkdir(); (p/'tests'/'test_x.py').write_text('from stdnum.nl.bsn import validate\nvalidate(x)')
            self.assertEqual(run('audit',d).returncode,0); self.assertEqual(run('audit',d,'--fail-on','medium').returncode,2)
        readme=(Path(__file__).resolve().parents[1]/'README.md').read_text()
        self.assertFalse(any(claims(prose(readme))))
        self.assertNotIn('the phrase',readme); self.assertNotIn('a tool that',readme)

if __name__ == '__main__': unittest.main()
