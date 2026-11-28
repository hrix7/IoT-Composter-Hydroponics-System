import json,subprocess,sys,tempfile,unittest
from pathlib import Path
from src.control_rules import evaluate
class ControlRuleTests(unittest.TestCase):
 def setUp(self):self.payload={'temperature_c':25,'ph':6,'ec_ms_cm':1.5,'timestamp':'illustrative'}
 def test_inclusive_boundaries_and_outside_actions(self):
  for values in [(18,5.5,.8),(32,6.8,2.4)]:
   r=evaluate(dict(zip(('temperature_c','ph','ec_ms_cm'),values)));self.assertEqual(r['status'],'within_range');self.assertTrue(all(v['ok'] for v in r['checks'].values()))
  r=evaluate({'temperature_c':33,'ph':5,'ec_ms_cm':3});self.assertEqual(r['status'],'attention_required');self.assertEqual(len(r['actions']),3)
 def test_every_nonfinite_field_rejected_before_status(self):
  for key in ('temperature_c','ph','ec_ms_cm'):
   for value in (float('nan'),float('inf'),-float('inf'),'NaN','Infinity','-Infinity'):
    with self.subTest(key=key,value=value):
     with self.assertRaises(ValueError):evaluate({**self.payload,key:value})
 def test_missing_boolean_null_and_malformed_values_rejected(self):
  for key in ('temperature_c','ph','ec_ms_cm'):
   for value in (True,None,[],{},'not numeric'):
    with self.assertRaises(ValueError):evaluate({**self.payload,key:value})
   bad=dict(self.payload);del bad[key]
   with self.assertRaises(ValueError):evaluate(bad)
  for value in (None,[],1):
   with self.assertRaises(ValueError):evaluate(value)
 def test_finite_numeric_strings_and_nonmutation(self):
  x={**self.payload,'temperature_c':'25.5'};before=dict(x);r=evaluate(x)
  self.assertEqual(r['checks']['temperature_c']['value'],25.5);self.assertEqual(r['timestamp'],'illustrative');self.assertEqual(x,before)
 def test_cli_invalid_measurements_have_no_status_output(self):
  with tempfile.TemporaryDirectory() as directory:
   path=Path(directory)/'input.json';path.write_text(json.dumps({**self.payload,'temperature_c':'NaN'}))
   r=subprocess.run([sys.executable,'src/control_rules.py',str(path)],capture_output=True,text=True)
   self.assertEqual(r.returncode,2);self.assertEqual(r.stdout,'');self.assertNotIn('NaN',r.stderr)

 def test_timestamp_metadata_not_a_freshness_claim(self):
  for value in (float('nan'),1,{},[]):
   with self.assertRaises(ValueError):evaluate({**self.payload,'timestamp':value})
  self.assertIsNone(evaluate({**self.payload,'timestamp':None})['timestamp'])
 def test_cli_malformed_json_is_not_echoed(self):
  with tempfile.TemporaryDirectory() as directory:
   path=Path(directory)/'input.json';path.write_text('private invalid record')
   result=subprocess.run([sys.executable,'src/control_rules.py',str(path)],capture_output=True,text=True)
   self.assertEqual(result.returncode,2);self.assertEqual(result.stdout,'');self.assertNotIn('private',result.stderr)
 def test_workflow_is_pinned_and_read_only(self):
  import re
  text=Path('.github/workflows/validate.yml').read_text()
  self.assertIn('contents: read',text);self.assertIn('persist-credentials: false',text)
  self.assertIn('schedule:',text);self.assertIn('python -m unittest discover -s tests -v',text)
  self.assertNotIn('pull_request_target',text);self.assertNotIn('secrets.',text)
  self.assertTrue(all(re.fullmatch('actions/[a-z-]+@[0-9a-f]{40}',v) for v in re.findall(r'uses:\s+(\S+)',text)))
