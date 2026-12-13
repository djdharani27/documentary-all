"""Validate a portable skill package, links, required guides and palette tokens.
Usage: python scripts/validate_skill.py [skill_root]
This is structural validation, not a claim of video or visual acceptance.
"""
from pathlib import Path
import re
import sys

def validate(root):
    errors=[]
    entry=root/'SKILL.md'
    if not entry.is_file():
        return ['Missing root SKILL.md']
    text=entry.read_text(encoding='utf-8-sig')
    match=re.match(r'^---\s*\n(.*?)\n---(?:\n|$)',text,re.S)
    if not match:
        errors.append('SKILL.md requires YAML frontmatter')
    else:
        for field in ('name','description'):
            if not re.search(r'^'+field+r':\s*\S',match.group(1),re.M):
                errors.append('Missing frontmatter field: '+field)
    required=('art-direction.md','creative-development.md','acceptance.md')
    for name in required:
        if not (root/'references'/name).is_file():
            errors.append('Missing reference: '+name)
    queue=[entry];seen=set()
    while queue:
        file=queue.pop()
        if file in seen: continue
        seen.add(file)
        content=file.read_text(encoding='utf-8-sig')
        # Match actual Markdown links, not arbitrary quoted path fragments.
        for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',content):
            target=target.strip().strip('<>')
            if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:',target) or target.startswith('#'): continue
            target=target.split('#')[0]
            if not target: continue
            linked=(file.parent/target).resolve()
            if not linked.is_relative_to(root):
                errors.append(f'{file.relative_to(root)}: nonportable link {target}')
            elif not linked.exists():
                errors.append(f'{file.relative_to(root)}: broken link {target}')
            elif linked.suffix.lower()=='.md': queue.append(linked)
        for token in ('TODO:','TBD:','[INSERT ','<YOUR_'):
            if token in content: errors.append(f'{file.relative_to(root)}: unfinished scaffold {token}')
    guide=root/'references'/'art-direction.md'
    if guide.exists():
        content=guide.read_text(encoding='utf-8')
        for token in ('#E9E1D6','#D2A24C','#231433','60%','30%','10%'):
            if token.lower() not in content.lower(): errors.append('Palette contract missing '+token)
    demo=root/'assets'/'graphic-demo.html'
    if not demo.is_file(): errors.append('Missing graphic-demo.html')
    else:
        html=demo.read_text(encoding='utf-8')
        for token in ('#E9E1D6','#D2A24C','#231433','window.renderAt','window.ready'):
            if token.lower() not in html.lower(): errors.append('Demo missing '+token)
        if re.search(r'(?:src|href)=[\"\']https?://',html): errors.append('Offline demo contains a remote dependency')
    return errors

if __name__=='__main__':
    root=(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]).resolve()
    failures=validate(root)
    for failure in failures: print('FAIL:',failure)
    if failures: sys.exit(1)
    print('PASS: entrypoint, linked references, portable paths, required palette and demo contract')
    print('Visual quality and video evidence require separate manual acceptance.')
