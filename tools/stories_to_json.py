"""Turn content/neighbor-stories-launch.md into the JSON the prototype embeds.

Usage: python3 tools/stories_to_json.py > /tmp/stories.json
"""
import json, re, sys, pathlib

SRC = pathlib.Path(__file__).resolve().parent.parent / 'content' / 'neighbor-stories-launch.md'

def lines_of(block):
    out = []
    for raw in block.strip().splitlines():
        raw = raw.strip()
        if not raw.startswith('>'): continue
        t = raw[1:].strip()
        if not t or t.startswith('*(') or t.startswith('*['): continue
        who, text = None, t
        m = re.match(r"^(Man|Woman|Boy|Girl):\s*(.*)$", t)
        if m: who, text = m.group(1), m.group(2)
        text = text.replace('*', '')
        out.append({'who': who, 'text': text})
    return out

def section(body, name):
    m = re.search(r'\*\*' + re.escape(name) + r':\*\*(.*?)(?=\n\*\*[A-Z][^*]*:\*\*|\Z)', body, re.S)
    return m.group(1) if m else ''

def main():
    md = SRC.read_text()
    stories = []
    for m in re.finditer(r'^## (N\d+-\d+) · ([^:]+): "([^"]+)"\n(.*?)(?=^## N|^---\s*\n\s*## Voice|\Z)', md, re.S | re.M):
        sid, cast, title, body = m.groups()
        topic = re.search(r'\*\*Topic:\*\* (\d+)\. ([^·\n]+)', body)
        pillar = re.search(r'Pillar (\d)', body)
        src = re.search(r'\*\*Source:\*\* \[([^\]]+)\]\(([^)]+)\)', body)
        skip = re.search(r'\*\[ write it \]\* · \*\[ ([^\]]+?) \]\*', body)
        walk = section(body, 'Walk-by').strip()
        exit_ = section(body, 'Exit').strip()
        stories.append({
            'id': sid, 'cast': cast.replace(' (tired)', '').strip(), 'tired': '(tired)' in cast, 'title': title,
            'topic': int(topic.group(1)), 'topicName': topic.group(2).strip(), 'pillar': int(pillar.group(1)) if pillar else 1,
            'source': {'title': src.group(1), 'url': src.group(2)} if src else None,
            'walkBy': walk, 'exit': exit_,
            'hook': lines_of(section(body, 'Hook')), 'story': lines_of(section(body, 'Story')),
            'wisdom': lines_of(section(body, 'Tiny wisdom')), 'prompt': lines_of(section(body, 'Prompt')),
            'skipLabel': skip.group(1) if skip else 'skip',
            'answered': lines_of(section(body, 'Reply (answered)')), 'skipped': lines_of(section(body, 'Reply (skipped)')),
        })
    json.dump(stories, sys.stdout, ensure_ascii=False, separators=(',', ':'))

if __name__ == '__main__':
    main()
