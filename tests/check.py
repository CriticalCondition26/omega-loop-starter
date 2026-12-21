"""Run offline from the starter folder. Python 3.10+ and Node 20+."""
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
subprocess.run(['python3', '-B', 'tests/test_omega.py'], cwd=root, check=True)
html = (root / 'extras/Omega-Setup.html').read_text(encoding='utf8')
assert "connect-src 'none'" in html
assert not re.search(r'<script\s+src|<iframe|fetch\(|localStorage|sessionStorage', html)
for doc in root.rglob('*.md'):
    for target in re.findall(r'\]\(([^)]+)\)', doc.read_text(encoding='utf8')):
        if not target.startswith(('https://', '#')):
            assert (doc.parent / target.split('#')[0]).exists(), (doc, target)
for name in ('omega-setup', 'omega-handoff', 'director-brief'):
    data = (root/'skills'/name/'SKILL.md').read_text(encoding='utf8')
    assert data.startswith('---\nname: '+name+'\ndescription: ')
with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp) / 'demo.zip'
    subprocess.run(['node', 'tests/guide.js', str(out)], cwd=root, check=True)
    with zipfile.ZipFile(out) as z:
        assert z.testzip() is None
        assert len(set(z.namelist())) == len(z.namelist()) == 10
        assert all(n.startswith('omega-private/') and '..' not in n for n in z.namelist())
        data = {n:z.read(n).decode('utf8') for n in z.namelist()}
        assert 'Quality — Ω' in data['omega-private/controls/core.md']
        assert 'Café' in data['omega-private/controls/project.md']
        assert 'Pine v1' in data['omega-private/01-Notion.md']
        assert 'Test marker:' not in data['omega-private/startup/AGENTS.md']
        assert 'Test marker:' not in data['omega-private/skills/first-repeat-job/SKILL.md']
print('Docs, skill names and all ten private archive members passed.')
