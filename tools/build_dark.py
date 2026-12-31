#!/usr/bin/env python3
"""Make the dark styles (styles/10k-dark etc.) from the normal ones, as a background for a drone ground station.

Usage: build_dark.py STYLES_DIR
Run it after build_styles.py. Only colours and the width of overhead lines change; shapes, order and filters are kept.

Colours are given by role, not inverted:
  amber   things to fly into: masts, power lines, chimneys, wind turbines, towers, cableways; runways in a darker amber
  red     areas with restrictions on the map: shooting areas, protection zones, border zone
  dim     everything else
Bright magenta, cyan, green and white are left free for the flight path, aircraft and geofence.
A colour with no dark counterpart stops the script, so that nothing light slips through.
"""
import base64, json, os, re, shutil, sys
from lxml import etree

LAND, HALO = '#14181d', '#0b0e12'
AMBER, RUNWAY, RED, NATURE = '#ffb000', '#a87400', '#ff5252', '#3d8f5b'
SYMBOL, FAINT, NAME, WATER_NAME = '#939ca8', '#4a515a', '#d8dee5', '#74b4dc'
WATER, SHORE = '#0c2b40', '#28658f'

COLORS = {
 # areas
 '#f7e6f7': '#23222c', '#f2cef2': '#23222c',                                   # built-up
 '#ffd980': '#20221a', '#fff266': '#1d241b', '#d1c7d1': '#1c2026',             # field, meadow, rock
 '#b3ff66': '#182a1e', '#e6ff80': '#1b2a1e', '#80ff80': '#1a2822', '#66ff66': '#1a2822', '#5c995c': '#33503d',
 '#ffffd9': '#24241e', '#e6cc80': '#272419', '#cfb873': '#272419', '#dbb18d': '#3a3128', '#ffff66': '#2a2919', '#ffff40': '#2a2919',
 '#f3f3e6': '#252a30', '#e6e6e6': '#252a30', '#ffb280': '#2a2a2d', '#ffa680': '#2a2a2d', '#d1d1d1': '#3a4048',
 '#c7ebeb': '#16252b', '#e6f5f5': '#162026', '#d1cc40': '#242718', '#5ce6e6': '#1d3d4c', '#b3ffff': '#12303f',
 '#b8d900': '#223020', '#f2cc00': '#3a3820',
 # water
 '#80ffff': WATER, '#0080ff': SHORE, '#0099ff': SHORE, '#00b2ff': SHORE, '#00b3ff': SHORE, '#0073e6': WATER_NAME, '#f2ffff': '#5f8aa3',
 # terrain
 '#ab5700': '#4b4335', '#a64d00': '#4b4335', '#660c00': '#5b4f3d', '#7c3900': '#5b4f3d', '#ff0000': '#5b4f3d',
 # roads: grey, brighter for larger ones
 '#cc0000': '#737d89', '#c70000': '#737d89', '#cc1400': '#737d89', '#cc4d00': '#5f6873', '#330500': '#98a2ae', '#999999': '#474d55',
 # railways
 '#005c80': '#4f7488', '#003d66': '#4f7488', '#005c99': '#4f7488', '#007acc': '#4f7488', '#264d4d': '#4f7488', '#99ffff': '#1d2b33',
 # buildings
 '#333333': '#5d6570', '#cccccc': '#434a54', '#998a99': '#434a54', '#997399': '#434a54',
 '#ff33ff': '#595173', '#e62ee6': '#595173', '#cc00cc': '#595173', '#00ff80': '#557060',
 # borders, vegetation, airfields
 '#4d00ff': '#8577c4', '#8000ff': RED, '#cc00ff': RED, '#00b300': NATURE, '#008000': '#2b4434', '#00ff00': '#33573f', '#32c232': '#33573f',
 '#ffff8c': '#30290f', '#ffe680': '#30290f', '#ff8066': '#6b4c10', '#ff7f66': '#6b4c10', '#ff3333': RUNWAY, '#f26161': RUNWAY,
 # symbols
 '#232323': '#232323',      # QGIS default for unused symbol parameters
 '#000000': SYMBOL, '#231f20': SYMBOL, '#4d4d4d': SYMBOL, '#666666': FAINT, '#ffffff': LAND,
}
PATTERN = {'#000000': '#3d434b', '#666666': '#3d434b', '#333333': '#3d434b'}
STONE = {'#000000': FAINT, '#231f20': FAINT}
TABLES = {   # colours that mean something else in these tables; names without the m100_ prefix
 'tieviiva': {'#000000': '#535c67'},
 'rautatie': {'#000000': '#1d2b33', '#ffffff': '#1d2b33'},
 'rautatieviiva': {'#000000': '#1d2b33'},
 'rakennus': {'#8000ff': '#595173', '#00b300': '#557060', '#000000': '#5d6570'},
 'rakennuspiste': {'#00b300': '#76917f'}, 'rakennusalue': {'#00b300': '#76917f'},
 'jyrkanne': STONE, 'maasto1viiva': STONE, 'kalliohalkeama': STONE, 'harvalouhikko': STONE, 'kivi': STONE, 'vesikivi': STONE,
 'metsamaankasvillisuus': STONE, 'kaislikko': STONE, 'puu': STONE, 'aita': {'#000000': FAINT}, 'rakennusviiva': {'#000000': FAINT},
 'vesiliikenneviiva': {'#333333': '#3f7396'}, 'vesikulkuvayla': {'#000000': '#3f7396'}, 'kaasujohto': {'#333333': FAINT},
 'peltoalue': {'#666666': '#2d3239'}, 'liikennealue': {'#666666': '#33383f'}, 'maastokuvionreuna': {'#000000': '#343a42'}, 'maasto2kuvionreuna': {'#000000': '#343a42'},
 'rakennusreunaviiva': {'#000000': FAINT}, 'tienroteksti': {'#cc00ff': '#a3adb8'},
 'hietikko': PATTERN, 'maaaineksenottoalue': PATTERN, 'kaatopaikka': PATTERN, 'louhos': PATTERN, 'taytemaa': PATTERN,
 'kivikko': PATTERN, 'vesikivikko': PATTERN, 'maaalue': PATTERN, 'maasto2alue': PATTERN,
}
LABEL = {'#000000': NAME, '#0080ff': WATER_NAME, '#ab5700': '#94835f', '#ffffff': HALO, '#00b300': '#6fbb88'}
HAZARD_TABLES = {'masto', 'savupiippu', 'tuulivoimala', 'vesitorni', 'nakotorni', 'kellotapuli', 'ilmarata', 'ilmaradankannatinpylvas',
                 'sahkolinja', 'sahkolinjansymboli', 'suurjannitelinjanpylvas', 'muuntoasema', 'lahestymisvalo', 'mastonkorkeus', 'savupiipunkorkeus'}
HAZARD_CODES = {'44800', '45300', '45500', '45800', '44500'}     # the same things in tables shared with other classes
HAZARD = {'#000000': AMBER, '#333333': AMBER, '#231f20': AMBER, '#ffffff': HALO}
OVERHEAD = {'sahkolinja', 'ilmarata'}      # drawn wider

def convert(path, table):
    tree = etree.parse(path); root = tree.getroot()
    table = table.replace('m100_', '')
    label, hazard = path.endswith('__teksti.qml'), table in HAZARD_TABLES
    codes = {}
    for r in root.iter('rule'):
        if r.get('symbol'): codes[r.get('symbol')] = set(re.findall(r'\d{5}', r.get('filter', '')))

    def recolor(node, danger, wide):
        def new(c):
            c = c.lower()
            for m in (HAZARD if danger else {}, LABEL if label else {}, TABLES.get(table, {}), COLORS):
                if c in m: return m[c]
            raise SystemExit(f'{path}: no dark colour for {c}')
        def svg(m):
            text = base64.b64decode(m.group(1)).decode()
            return 'base64:' + base64.b64encode(re.sub(r'#[0-9a-fA-F]{6}\b', lambda c: new(c.group()), text).encode()).decode()
        def rgba(m):
            r, g, b, a = (int(x) for x in m.groups()[:4])
            if a == 0: return m.group()
            h = new(f'#{r:02x}{g:02x}{b:02x}')
            return ','.join(str(int(h[i:i + 2], 16)) for i in (1, 3, 5)) + f',{a}'
        def value(v):
            v = re.sub(r'base64:([A-Za-z0-9+/=]+)', svg, v)
            v = re.sub(r'^(\d{1,3}),(\d{1,3}),(\d{1,3}),(\d{1,3})(,(?:rgb|hsv|hsl|cmyk).*)?$', rgba, v)
            return re.sub(r"'(#[0-9a-fA-F]{6})'", lambda m: f"'{new(m.group(1))}'", v)
        for e in node.iter():
            if not isinstance(e.tag, str): continue
            # QGIS writes these for things that are switched off
            if e.tag in ('callout', 'background', 'shadow', 'dxffield'): continue
            if any(p.tag in ('callout', 'background', 'shadow') for p in e.iterancestors()): continue
            for a, v in e.attrib.items():
                if a not in ('value', 'textColor', 'bufferColor', 'previewBkgrdColor'): continue
                if a == 'previewBkgrdColor': continue
                e.set(a, value(v))
            if wide and e.tag == 'Option' and e.get('name') == 'line_width': e.set('value', str(round(float(e.get('value')) * 1.6, 2)))

    symbols = root.find('.//renderer-v2/symbols')
    if symbols is not None:
        for s in symbols:
            recolor(s, hazard or bool(codes.get(s.get('name'), set()) & HAZARD_CODES), table in OVERHEAD)
    labeling = root.find('labeling')
    if labeling is not None: recolor(labeling, hazard, False)
    return tree

def main():
    styles = sys.argv[1]
    for name in ('10k', '50k', '100k'):
        src, dst = os.path.join(styles, name), os.path.join(styles, name + '-dark')
        order = json.load(open(os.path.join(src, 'order.json')))
        if os.path.isdir(dst): shutil.rmtree(dst)
        os.makedirs(dst)
        for item in order:
            convert(os.path.join(src, item['qml']), item['table']).write(os.path.join(dst, item['qml']), encoding='utf-8')
        json.dump(order, open(os.path.join(dst, 'order.json'), 'w'), indent=1)
        print(name + '-dark:', len(order), 'styles')

if __name__ == '__main__': main()
