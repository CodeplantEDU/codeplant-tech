"""Host-only assertions: no Pico, servo or measured waveform execution."""
import ast,contextlib,copy,io,json,pathlib,sys,types
from unittest.mock import patch
p=pathlib.Path(__file__).resolve().parent
source=(p/'main.py').read_text(encoding='utf8');ast.parse(source)
assert '```python\n'+source.rstrip()+'\n```' in (p/'README.md').read_text(encoding='utf8')
d=json.loads((p/'diagram.json').read_text(encoding='utf8'))
def nets(data):
 groups=[]
 for a,b,c,_ in data['connections']:
  g={a,b};same=[x for x in groups if x&g]
  for x in same:g|=x;groups.remove(x)
  groups.append(g)
 return {frozenset(g) for g in groups}
expected = {
    frozenset(('pico:GP18', 'servo1:PWM')),
    frozenset(('extplus:VCC', 'servo1:V+')),
    frozenset(('pico:GND.5', 'servo1:GND', 'extgnd:GND')),
}
assert nets(d) == expected
assert {(a,b,color) for a,b,color,_ in d['connections']} == {
    ('pico:GP18', 'servo1:PWM', 'yellow'),
    ('extplus:VCC', 'servo1:V+', 'red'),
    ('extgnd:GND', 'servo1:GND', 'black'),
    ('pico:GND.5', 'extgnd:GND', 'black'),
}
parts = {part['id']: part['type'] for part in d['parts']}
assert parts == {'pico':'wokwi-pi-pico','servo1':'wokwi-servo',
                 'extplus':'wokwi-vcc','extgnd':'wokwi-gnd'}
for forbidden in ('pico:3V3', 'pico:VSYS', 'pico:VBUS', 'pico:GP18'):
    bad = copy.deepcopy(d)
    bad['connections'].append(['extplus:VCC', forbidden, 'red', []])
    assert nets(bad) != expected


def run(changes=None,fail=None):
 code=source
 for a,b in (changes or {}).items():code=code.replace(a,b)
 events=[];count=[0]
 class Pin:
  OUT=1
  def __init__(self,n,mode,value):assert(n,mode,value)==(18,1,0);events.append(('pin',18,0))
  def init(self,mode,value):assert(mode,value)==(1,0);events.append(('low',))
 class PWM:
  def __init__(self,pin,*,freq,duty_ns):
   assert(freq,duty_ns)==(50,1500000);events.append(('init',freq,duty_ns))
   if fail=='init':raise OSError('synthetic init')
  def duty_ns(self,n):
   assert 1400000<=n<=1600000;events.append(('pulse',n))
   if fail=='update':raise OSError('synthetic update')
  def deinit(self):
   events.append(('deinit',))
   if fail=='deinit':raise OSError('synthetic deinit')
 def sleep(n):
  assert n>=2000;events.append(('sleep',n));count[0]+=1
  if count[0]>=5:raise KeyboardInterrupt()
 machine=types.ModuleType('machine');machine.Pin=Pin;machine.PWM=PWM
 time=types.ModuleType('time');time.sleep_ms=sleep
 out=io.StringIO()
 with patch.dict(sys.modules,{'machine':machine,'time':time}),contextlib.redirect_stdout(out):
  try:exec(compile(code,'main.py','exec'),{'__name__':'__main__'})
  except OSError:
   assert fail=='deinit'
 return events,out.getvalue()
ev,out=run();assert out.count('command_us =')==1;assert ev[-2:]==[('deinit',),('low',)];assert 'STOP:' in out
assert [v[1] for v in ev if v[0]=='pulse']==[1500000]*5
ev,out=run({'COMPARE = False':'COMPARE = True'});assert [v[1] for v in ev if v[0]=='pulse']==[1500000,1400000,1500000,1600000,1500000]
ev,_=run({'COMPARE = False':'COMPARE = True','STEP_US = 100':'STEP_US = 50'});assert [v[1] for v in ev if v[0]=='pulse']==[1500000,1450000,1500000,1550000,1500000]
for changes in [{'CENTER_US = 1500':'CENTER_US = 1700'},{'STEP_US = 100':'STEP_US = 101'},{'HOLD_MS = 2000':'HOLD_MS = 20'},{'COMPARE = False':'COMPARE = True','CENTER_US = 1500':'CENTER_US = 1400'}]:
 ev,out=run(changes);assert ev==[] and 'PWM_ERROR:' in out
for fail in ['init','update','deinit']:
 ev,out=run(fail=fail);assert ev[-1]==('low',)
 if fail!='deinit':assert 'PWM_ERROR:' in out
ns={};exec(ast.get_source_segment(source, next(node for node in ast.parse(source).body if isinstance(node,ast.FunctionDef) and node.name=='check_pulse')),ns)
for v in [1400,1500,1600]:assert ns['check_pulse'](v)==v
for v in [1399,1601,1500.0,'1500']:
 try:ns['check_pulse'](v)
 except ValueError:pass
 else:raise AssertionError(v)
print('PASS: three exact nets, direct signal, separate supply, README code, synthetic PWM settings/ranges/cleanup; host only')
