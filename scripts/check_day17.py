"""Read-only checks for Day 17 reports, final images, manifest and CVAT boxes."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from simkit.cvat import parse_xml  # noqa: E402
from simkit.labels import ROAD  # noqa: E402


def main():
    folder = ROOT / 'ai_images'
    images = sorted(p for p in folder.iterdir() if p.suffix.lower() in {'.png', '.jpg', '.jpeg', '.webp'})
    assert 20 <= len(images) <= 30, f'Expected 20–30 images; found {len(images)}'
    groups, sizes, hashes = Counter(), {}, {}
    for p in images:
        match = re.fullmatch(r'g([1-5])_\d{2}\.png', p.name)
        assert match, f'Unexpected image name: {p.name}'
        groups['G' + match[1]] += 1
        with Image.open(p) as image:
            image.load()
            sizes[p.name] = image.size
            assert image.format == 'PNG' and image.width > image.height
        digest = hashlib.sha256(p.read_bytes()).hexdigest()
        assert digest not in hashes.values(), f'Duplicate image bytes: {p.name}'
        hashes[p.name] = digest
    assert all(groups[f'G{i}'] >= 4 for i in range(1, 6)), f'Incomplete groups: {groups}'
    found = parse_xml(folder / 'boxes.xml', 'Day17-ai-images', sizes, ROAD)
    classes, occluded, warnings = Counter(), 0, []
    for name, boxes in found.items():
        assert boxes, f'No boxes in {name}'
        seen = set()
        for box in boxes:
            key = (box['label'], *box['bounds'])
            assert key not in seen, f'Duplicate box: {name} {key}'
            seen.add(key)
            classes[box['label']] += 1
            occluded += box['occluded'] == '1'
            x, y, r, b = box['bounds']
            if r - x < 20 or b - y < 20:
                warnings.append(f'{name}: small {box["label"]} box {r-x:.1f}×{b-y:.1f}')
    assert set(classes) == set(ROAD), f'Missing class: {classes}'
    manifest = json.loads((ROOT / 'report/ai_manifest.json').read_text(encoding='utf-8'))
    assert len(manifest['images']) == len(images)
    assert {row['filename'] for row in manifest['images']} == set(sizes)
    for row in manifest['images']:
        name = row['filename']
        assert row['sha256'] == hashes[name], f'Image changed since freeze: {name}'
        assert (row['width'], row['height']) == sizes[name]
        assert row['boxes'] == len(found[name])
    generation = json.loads((ROOT / 'report/ai_generation.json').read_text(encoding='utf-8'))
    kept = {r['filename'] for r in generation['records'] if r['decision'] == 'keep'}
    assert kept == set(sizes), 'Generation log and selected images differ'
    assert all(r['prompt'].strip() and r['qc_note'].strip() for r in generation['records'])
    carla = (ROOT / 'report/carla_review.md').read_text(encoding='utf-8')
    sections = re.findall(r'^## \d+\. (\S+\.png)\n(.*?)(?=^## |\Z)', carla, re.M | re.S)
    assert len(sections) == 30
    for name, body in sections:
        for label in ('Hiện trạng', 'Nhận xét nhãn', 'Cần cải thiện kịch bản'):
            assert re.search(rf'^- \*\*{label}:\*\* \S.+$', body, re.M), (name, label)
    ai = (ROOT / 'report/ai_images.md').read_text(encoding='utf-8')
    for marker in ('Model / công cụ', 'Prompt', 'Số ảnh', 'Lỗi', 'CARLA'):
        assert marker in ai, f'Missing report content: {marker}'
    for report in (ROOT / 'report/carla_review.md', ROOT / 'report/ai_images.md'):
        for target in re.findall(r'\]\(([^)]+)\)', report.read_text(encoding='utf-8')):
            if '://' not in target and not target.startswith('#'):
                assert (report.parent / target.split('#')[0]).exists(), f'Broken link in {report.name}: {target}'
    print(f'PASS: {len(images)} unique PNGs; groups {dict(sorted(groups.items()))}')
    print(f'PASS: CVAT 1.1 XML; {sum(classes.values())} boxes; classes {dict(classes)}; {occluded} occluded')
    print('PASS: image hashes, dimensions and generation decisions match frozen manifest')
    print('PASS: 30 CARLA reviews, AI report content and local report links')
    for warning in warnings:
        print('REVIEW:', warning)
    if not warnings:
        print('PASS: no annotated box has width or height below 20 px')
    print('Scope: structural checks; visual quality is documented in report/ai_images.md.')


if __name__ == '__main__':
    main()
