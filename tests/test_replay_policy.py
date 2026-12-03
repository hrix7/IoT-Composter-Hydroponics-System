import copy,json,unittest
from pathlib import Path
from src.replay_policy import replay_high_temperature as replay
def reading(now,t):return dict(now=now,record=dict(time=now,values=[t,6,1.5]))
class Replay(unittest.TestCase):
 def test_hand_states_and_no_mutation(self):
  rows=[reading(0,33),reading(1,34),reading(2,31.5),reading(3,31),reading(4,30)]
  before=copy.deepcopy(rows);r=replay(rows)
  self.assertEqual([v['display'] for v in r],['unknown','high','high','high','normal'])
  self.assertEqual(rows,before)
 def test_missing_repeat_stale_future_reset_confirmation(self):
  rows=[reading(0,33),dict(now=1,record=None),reading(2,33),dict(now=3,record=dict(time=2,values=[33,6,1.5])),reading(4,34),reading(5,34)]
  r=replay(rows);self.assertEqual([v['display'] for v in r],['unknown']*5+['high'])
  self.assertEqual(replay([dict(now=31,record=dict(time=0,values=[33,6,1.5]))])[0]['reason'],'Stale record')
  self.assertEqual(replay([dict(now=0,record=dict(time=1,values=[33,6,1.5]))])[0]['reason'],'Future timestamp')
 def test_boundaries_and_invalid_domain(self):
  self.assertEqual(replay([reading(0,32)],confirmation=1)[0]['display'],'normal')
  self.assertEqual(replay([dict(now=30,record=dict(time=0,values=[33,6,1.5]))],confirmation=1)[0]['display'],'high')
  for config in [dict(confirmation=True),dict(clear_at=32),dict(max_age=-1)]:
   with self.assertRaises(ValueError):replay([reading(0,33)],**config)
  with self.assertRaises(ValueError):replay([reading(0,33),reading(0,33)])
  self.assertEqual(replay([dict(now=0,record=dict(time=0,values=[True,6,1.5]))])[0]['display'],'unknown')
 def test_original_synthetic_example(self):
  rows=json.loads(Path('examples/synthetic_temperature_replay.json').read_text());r=replay(rows)
  self.assertEqual(len(r),16);self.assertEqual(r[-1]['display'],'normal');self.assertEqual(r[10]['reason'],'Repeated or out-of-order reading')
