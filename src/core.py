import json
def run(root):
 items=[{'file':'demo_a.wav','source':'creator-upload','license':'CC-BY','consent':'recorded','allowed_use':'analysis-only'},{'file':'demo_b.wav','source':'commissioned','license':'custom','consent':'recorded','allowed_use':'training'}];issues=[x['file'] for x in items if x['consent']!='recorded' or not x['license']];p=root/'artifacts/provenance_report.json';p.parent.mkdir(exist_ok=True);p.write_text(json.dumps({'items':items,'review_required':issues},indent=2));return p
