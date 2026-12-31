#!/usr/bin/env python3
"""Convert the National Land Survey's GeoServer SLD styles (1:10 000, 1:50 000 and 1:100 000) to QGIS QML.

Usage: build_styles.py PATH_TO/geoserver-configurations STYLES_DIR [10k|50k|100k]
Writes one folder per map (STYLES_DIR/10k etc.), or only the one named.
Source: https://github.com/nlsfi/geoserver-configurations (CC BY 4.0, Maanmittauslaitos)
Only needed to regenerate styles/; using the styles does not require it.
"""
import base64, json, math, os, re, sys
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
from lxml import etree
from qgis.PyQt.QtCore import Qt, QPointF
from qgis.PyQt.QtGui import QColor
from qgis.core import *

SRC, SET = sys.argv[1], sys.argv[3] if len(sys.argv) > 3 else None
SETS = {
 '10k': dict(prefix='peruskartta', group='layergroup_peruskartta.txt', svg='peruskartta',
             scale=3500,           # which of the SLD's scale variants to use
             min_scale=30000,      # hide layers when zoomed out further than this
             band=17.0, pattern=1.0, dash_row=1.0, text=4.3, halo=2.2, italic=3.5, label_filter='"kohderyhma" <> 62'),
 '50k': dict(prefix='maastokartta_50k', group='layergroup_maastokartta_50k.txt', svg='maastokartta',
             scale=15000, min_scale=150000,
             band=40.0, pattern=1.8, dash_row=2.0, text=2.17, track=7.5, halo=6, italic=7, label_filter='"kohderyhma" = 62',
             wider=2.0,            # every line in the current raster is this much wider than in the SLD
             slash=5.0,            # diagonal hatching is thinner
             recolor={'#f2daf2': '#f7e6f7', '#80ff80': '#66ff66', '#ffb380': '#ffb280', '#f2f2e6': '#f3f3e6', '#bf0000': '#c70000',
                      '#330000': '#330500', '#00b200': '#00b300', '#cc00cc': '#e62ee6', '#0099ff': '#005c80'}),
 # separate vector product, "Maastokartta 1:100 000"; make_project.py names its tables m100_*
 '100k': dict(prefix='maastokartta_100k', group='layergroup_maastokartta_100k.txt', svg='maastokartta_100k',
              recolor={'#330000': '#330500', '#0019ff': '#0080ff', '#8000ff': '#cc00ff'}, slash=10.0,
              scale=30000, min_scale=300000, band=64.0, pattern=3.6, dash_row=4.0, text=0.98, track=3, wider=4.0, halo=12, italic=8),
}
if SET is None:              # one process per set, the settings are module-wide
    import subprocess
    sys.exit(max(subprocess.call([sys.executable, *sys.argv, s]) for s in SETS))
S = SETS[SET]
OUT = os.path.join(sys.argv[2], SET)
HERE = os.path.dirname(os.path.abspath(__file__))
MU = QgsUnitTypes.RenderMapUnits
SCALE, MIN_SCALE, PREFIX = S['scale'], S['min_scale'], S['prefix']

# Tables sharing one of the SLD's catch-all styles: which kohdeluokka codes each holds
CODES = {
 'hautausmaa': [32200], 'puisto': [32900], 'maatalousmaa': [32611, 32612], 'urheilujavirkistysalue': [33100],
 'kallioalue': [34100], 'kalliosymboli': [34100], 'niitty': [32800], 'maaaineksenottoalue': [32111, 32112, 32113],
 'kaatopaikka': [32300], 'louhos': [32500], 'hietikko': [34300], 'varastoalue': [38900], 'taytemaa': [33000],
 'jarvi': [36200], 'meri': [36211], 'virtavesialue': [36313], 'soistuma': [35300],
 'suo': [35411, 35412, 35421, 35422], 'muuavoinalue': [39110, 39120, 39130], 'allas': [44300], 'tulvaalue': [38400],
 'maatuvavesialue': [38300], 'autoliikennealue': [32421],
 'lentokenttaalue': [32411, 32412, 32413, 32414, 32415, 32416, 32417, 32418],
 'suojelualueenreunaviiva': [72000], 'ampumaalue': [62100], 'suojaalueenreunaviiva': [62200],
 'suojametsanreunaviiva': [72500, 72700], 'metsanraja': [39500], 'rajavyohykkeentakaraja': [82200],
 'kivikko': [34700], 'vesikivikko': [38600], 'luiska': [34800], 'pato': [30300], 'sulkuportti': [30400],
 'rakennusreunaviiva': [44300], 'jyrkanne': [34400], 'kalliohalkeama': [34500], 'suojanne': [35500],
 'puurivi': [35200], 'aita': [44211, 44213], 'aallonmurtaja': [44100], 'ilmarata': [44500], 'rakennelma': [45700],
 'muuntoasema': [22200], 'vesikulkuvayla': [16511, 16512, 16521, 16522], 'pistolaituriviiva': [45111, 45112],
 'harvalouhikko': [34200], 'rautatiensymboli': [14191, 14192], 'muuntaja': [22100], 'putkijohdonsymboli': [26191],
 'sahkolinjansymboli': [22394, 22395], 'suurjannitelinjanpylvas': [22392], 'tunnelinaukko': [16800],
 'kellotapuli': [44600], 'ilmaradankannatinpylvas': [44591], 'tuulivoimala': [45500], 'masto': [44800],
 'muistomerkki': [44900], 'savupiippu': [45300], 'nakotorni': [45000], 'tervahauta': [45400],
 'lahestymisvalo': [44700], 'portti': [45200], 'vesitorni': [45800], 'tulentekopaikka': [45710],
 'tiesymboli': [12200], 'karttasymboli': [32191, 32192, 32291, 32891, 38991],
 'rauhoitettukohde': [72310, 72320, 72330, 72340], 'kivi': [34600], 'merkittavaluontokohde': [34900], 'puu': [35100],
 'lahde': [36100], 'virtausnuoli': [36391, 36392, 36393], 'vesikuoppa': [36400], 'vedenottamo': [26200],
 'vesikivi': [38511, 38512, 38513], 'metsamaankasvillisuus': [32710, 32713, 32714, 32715, 32719],
 'kaislikko': [38100], 'uittolaite': [38800], 'vesikulkuvaylankulkusuunta': [16505, 16506, 16507],
 'ankkuripaikka': [16600], 'kolmiopiste': [95111, 95112, 95113], 'hylky': [16712, 16721, 16722],
 'korkeuskiintopiste': [95211, 95212, 95213], 'turvalaite': range(16120, 16220),
 # only in the 1:50 000 catch-all styles
 'taajaanrakennettualue': [40200], 'taajaanrakennetunalueenreuna': [40100], 'viettoviiva': [52192, 54192, 54592],
 'kunnanhallintoraja': [84111, 84112, 84113, 84115], 'aluemerenulkoraja': [82100], 'sisaistenaluevesienulkoraja': [82300],
 'sahkolinja': [22311], 'valtakunnanrajapyykki': [82500],
}
if SET == '100k':
    CODES = {
     'taajamaalue': [40200], 'kallio': [34100], 'peltoalue': [32611, 32612, 32800], 'liikennealue': [32421, 32441, 32442],
     'maaalue': [35411, 35412, 35421, 35422, 32200, 32900, 33100, 34300, 32111, 32112, 32113, 32300, 32500, 33000, 34700],
     'maasto2alue': [38900, 38600, 39120], 'vesialue': [36200, 36211, 36315, 36316, 44300], 'kiitotieviiva': [32431, 32432],
     'korkeusviiva': [52100], 'metsaraja': [39500], 'suojametsaraja': [72500], 'ampumaraja': [62100], 'suojaalue': [62200],
     'rajavyohykeraja': [82200], 'vesiviiva': [36311, 36312, 36314, 36316], 'maasto1viiva': [34400],
     'vesirakennelmaviiva': [30300, 30400], 'rakennusalue': [42213, 42223, 42233, 42243, 42253, 42263],
     'rakennuspiste': [42213, 42223, 42233, 42243, 42253, 42263, 42270, 44800, 45500, 45800],
     'tieviiva': [12111, 12112, 12121, 12122, 12131, 12132, 12141, 12151, 12152], 'rautatieviiva': [14110, 14131],
     'hallintoalueraja': [84111, 84112, 84113, 84115, 82100], 'rautatiepiste': [14200], 'rakennusviiva': [44211, 44500],
     'sahkolinja': [22311], 'kaasujohto': [26111], 'vesiliikenneviiva': [16511, 16512], 'majakkapiste': [16126],
    }
# layer names in MML's 1:50 000 layer group that are database views of these tables
VIEWS = {'suojaalue': 'suojaalueenreunaviiva', 'vesikivi_pinnalla': 'vesikivi', 'vesikivi_pinnanylapuoli': 'vesikivi',
         'vesikivi_pinnanalapuoli': 'vesikivi'}
STONES = {'vesikivi_pinnalla': 38512, 'vesikivi_pinnanylapuoli': 38513, 'vesikivi_pinnanalapuoli': 38511}
# codes used by two tables, told apart by kohderyhma
GROUP = {'kallioalue': 64, 'kalliosymboli': 13, 'allas': 75, 'rakennusreunaviiva': 27,
         'vesialue': 64, 'vesiviiva': 19, 'rakennusalue': 75, 'rakennuspiste': 47}
# one-sided hatched bands; the originals are precomputed buffer tables in PostGIS
BUFFER = ('_peruskartta_buffer_view', '_maastokartta_buffer_view', '_buffer')
BUFFER_CODES = dict(CODES, valtakunnanraja=[84111])
BUFFER_TABLE = {'valtakunnanraja': 'kunnanhallintoraja' if SET != '100k' else 'hallintoalueraja'}
# Inside of closed boundaries, right-hand side of open ones. The right side is taken as "everything minus left"
# because a direct inner offset fails on boundaries that almost close on themselves.
BAND = ('if(is_closed($geometry), '
        'difference(make_valid(make_polygon($geometry)), buffer(make_valid(make_polygon($geometry)), -{w})), '
        "difference(buffer($geometry, {w}, 8, 'flat'), single_sided_buffer($geometry, {w}, 8, 1)))")
POLYGON_BAND = f"difference($geometry, buffer($geometry, -{S['band']}))"
RAIL = {'stroke-dasharray': '48 12', 'stroke-dashoffset': 60, 'stroke-linecap': 'round'}
TRAM = '("kohdeluokka" IN (14141, 14151) AND "tasosijainti" IN (0, -1) AND "valmiusaste" = 0)'
# Classes and changes newer than the 2018 SLDs, read off the current raster.
# Street-running track (14142, 14152) and tram bridges are not drawn there, so they are left out here too. (level, filter, title, pen)
METRO = '("kohdeluokk" = 14131 AND "valmiusast" = 0 AND "vertikaali" = -11)'
ADDITIONS = {
 'maastokartta_100k_tiet_ja_rautatiet': {'rautatieviiva': [
  (2, METRO, 'Metro tunnelissa', {'stroke-width': 24, 'stroke-dasharray': '24 24', 'stroke-dashoffset': 24})]},
 'peruskartta_raideliikenne_pinnalla': [
  (2, '("kohdeluokka" IN (14141, 14151) AND "tasosijainti" IN (0, -1))', 'Raitiotie / pikaraitiotie, erillinen väylä', {'stroke-width': 6}),
  (3, '("kohdeluokka" IN (14141, 14151) AND "tasosijainti" IN (0, -1))', 'Raitiotie / pikaraitiotie, erillinen väylä, sisus',
   {'stroke': '#99ffff', 'stroke-width': 1, 'stroke-dasharray': '25 25'})],
 'maastokartta_50k_raideliikenne_pinnalla': [
  (2, TRAM, 'Raitiotie / pikaraitiotie', {'stroke': '#005c80', 'stroke-width': 10}),
  (3, TRAM, 'Raitiotie / pikaraitiotie, täyttö', {'stroke-width': 3, **RAIL})],
}
AFTER = {'varastoalue': [('satamaalue', '#f3f3e6')]}   # extra plain-colour areas, drawn right after the key table
SKIP = {'piste'}  # printed-sheet coordinate crosses, not map data

def ln(e): return etree.QName(e).localname if isinstance(e.tag, str) else ''
def kids(e): return [x for x in e if isinstance(x.tag, str)]
def desc(e, *path):
    for p in path:
        e = next((x for x in kids(e) if ln(x) == p), None) if e is not None else None
    return e

OPS = {'PropertyIsEqualTo': '=', 'PropertyIsNotEqualTo': '<>', 'PropertyIsGreaterThan': '>', 'PropertyIsLessThan': '<',
       'PropertyIsGreaterThanOrEqualTo': '>=', 'PropertyIsLessThanOrEqualTo': '<='}

def expr(e, deg=False):
    """OGC filter/expression element -> QGIS expression."""
    n, k = ln(e), kids(e)
    if n == 'Filter': return expr(k[0])
    if n in ('And', 'Or'): return '(' + f' {n.upper()} '.join(expr(x) for x in k) + ')'
    if n == 'Not': return f'NOT ({expr(k[0])})'
    if n in OPS: return f'{expr(k[0])} {OPS[n]} {k[1].text.strip()}'
    if n == 'PropertyIsLike': return f'{expr(k[0])} LIKE \'{k[1].text.strip().replace("*", "%").replace(".", "_")}\''
    if n == 'PropertyName': return f'"{e.text.strip()}"'
    if n == 'Literal': return e.text.strip()
    if n in ('Add', 'Sub', 'Mul', 'Div'):
        return '(' + {'Add': ' + ', 'Sub': ' - ', 'Mul': ' * ', 'Div': ' / '}[n].join(expr(x) for x in k) + ')'
    if n == 'Function':
        if e.get('name') == 'area': return '$area'
        f = {'toDegrees': 'degrees', 'sin': 'sin', 'cos': 'cos', 'tan': 'tan'}[e.get('name')]
        return f'{f}({", ".join(expr(x) for x in k)})'
    raise ValueError(n)

def css(e):
    c = {x.get('name'): (x.text or '').strip() for x in kids(e) if ln(x) == 'CssParameter'}
    return {k: S.get('recolor', {}).get(v.lower(), v) for k, v in c.items()}

SVG = {}
def svg(name):
    """-> (embedded path, width/height)"""
    if name not in SVG:
        f = os.path.join(SRC, 'styles', S['svg'], name)
        if not os.path.exists(f): f = os.path.join(SRC, 'styles', 'peruskartta', name)   # SLo.svg is missing from the 1:50 000 set
        root = etree.parse(f, etree.XMLParser(huge_tree=True, remove_comments=True)).getroot()
        size = [float(re.match(r'[\d.]+', root.get(a)).group()) for a in ('width', 'height')]
        ns = 'http://www.w3.org/2000/svg'
        for x in list(root.iter()):   # drop editor metadata
            if isinstance(x.tag, str) and (etree.QName(x).namespace != ns or ln(x) == 'metadata') and x.getparent() is not None:
                x.getparent().remove(x)
        for x in root.iter():
            for a in list(x.attrib):
                if a.startswith('{') and 'xlink' not in a: del x.attrib[a]
        etree.cleanup_namespaces(root)
        SVG[name] = ('base64:' + base64.b64encode(etree.tostring(root)).decode(), size[0] / size[1])
    return SVG[name]

def pen(c, map_units=True):
    l = QgsSimpleLineSymbolLayer(QColor(c.get('stroke', '#000000')), float(c.get('stroke-width', 1)) + S.get('wider', 0))
    if SET == '100k' and c.get('stroke') == '#4d00ff': l.setWidth(float(c['stroke-width']))      # borders keep their 2018 width
    l.setWidthUnit(MU)
    cap = {'round': Qt.PenCapStyle.RoundCap, 'square': Qt.PenCapStyle.SquareCap}.get(c.get('stroke-linecap'), Qt.PenCapStyle.FlatCap)
    l.setPenCapStyle(cap)
    l.setPenJoinStyle(Qt.PenJoinStyle.RoundJoin)
    if c.get('stroke-dasharray'):
        l.setUseCustomDashPattern(True)
        l.setCustomDashVector([float(x) for x in c['stroke-dasharray'].split()])
        l.setCustomDashPatternUnit(MU)
        l.setDashPatternOffset(float(c.get('stroke-dashoffset', 0)))
        l.setDashPatternOffsetUnit(MU)
    return l

def solid(color):
    f = QgsSimpleFillSymbolLayer(QColor(color))
    f.setStrokeStyle(Qt.PenStyle.NoPen)
    return f

def hatch(stroke, angle, distance):
    f = QgsLinePatternFillSymbolLayer()
    f.setLineAngle(angle); f.setDistance(distance); f.setDistanceUnit(MU)
    f.setSubSymbol(QgsLineSymbol([pen(stroke)]))
    f.setCoordinateReference(Qgis.SymbolCoordinateReference.Viewport)  # keep lines continuous across polygons
    return f

def markers(symbol, dx, dy):
    f = QgsPointPatternFillSymbolLayer()
    for s, v in ((f.setDistanceX, dx), (f.setDistanceY, dy)): s(v)
    f.setDistanceXUnit(MU); f.setDistanceYUnit(MU)
    f.setSubSymbol(symbol)
    f.setCoordinateReference(Qgis.SymbolCoordinateReference.Viewport)
    return f

def svg_fill(path, width):
    f = QgsSVGFillSymbolLayer(path, width)
    f.setPatternWidthUnit(MU)
    f.setSubSymbol(QgsLineSymbol([QgsSimpleLineSymbolLayer(QColor(0, 0, 0, 0), 0, Qt.PenStyle.NoPen)]))
    return f

def tile(name, color, grow=1, wide=1):
    """Seamless pattern tiles. dots.svg is one repeat of MML's Phko_*.svg; quarry.svg and boulders.svg
    are the patterns used in the current raster, which differ from the ones in the 2018 repository."""
    text = open(os.path.join(HERE, name + '.svg')).read().replace('param(fill) #000000', color).replace('#000000', color)
    if grow != 1:      # enlarge each triangle around its own centre
        def bigger(m):
            p = [[float(v) for v in q.split()] for q in re.split('[ML]', m.group(0)[:-1]) if q]
            cx, cy = sum(q[0] for q in p) / len(p), sum(q[1] for q in p) / len(p)
            return 'M' + 'L'.join(f'{cx + (x - cx) * grow:.2f} {cy + (y - cy) * grow:.2f}' for x, y in p) + 'z'
        text = re.sub(r'M[-\d. L]+z', bigger, text)
        text = re.sub(r'(<circle[^>]* r=")([\d.]+)', lambda m: m.group(1) + f'{float(m.group(2)) * grow:.2f}', text)
    width = float(re.search(r'width="([\d.]+)"', text).group(1))
    return svg_fill('base64:' + base64.b64encode(text.encode()).decode(), width * S['pattern'] * wide)

def dashes(color):
    # one repeat of Psoist_*.svg, whose full tile is 2.8 km wide
    text = (f'<svg xmlns="http://www.w3.org/2000/svg" width="27" height="30" viewBox="0 0 27 30"><g fill="{color}">'
            '<rect x="0" y="5" width="20.3" height="3"/><rect x="0" y="20" width="6.8" height="3"/>'
            '<rect x="13.5" y="20" width="13.5" height="3"/></g></svg>')
    return svg_fill('base64:' + base64.b64encode(text.encode()).decode(), 27 * S['dash_row'])

def fill_layers(sym):
    if desc(sym, 'Geometry') is not None:     # hatched band inside the edge of a polygon
        g = QgsGeometryGeneratorSymbolLayer.create({'geometryModifier': POLYGON_BAND, 'SymbolType': 'Fill'})
        g.setSubSymbol(QgsFillSymbol(pattern_layers(sym))); return [g]
    return pattern_layers(sym)

def pattern_layers(sym):
    fill = desc(sym, 'Fill')
    if SET == '50k' and fill is not None and css(fill).get('fill') == '#000000': return [solid('#333333')]     # buildings
    if fill is None:                    # outline only
        c = css(desc(sym, 'Stroke'))
        l = pen(c); l.setPenJoinStyle(Qt.PenJoinStyle.MiterJoin)
        return [l]
    g = desc(fill, 'GraphicFill', 'Graphic')
    if g is None and SET == '100k' and desc(sym, 'Stroke') is not None:      # large buildings
        l = pen(css(desc(sym, 'Stroke'))); l.setPenJoinStyle(Qt.PenJoinStyle.MiterJoin)
        return [solid(css(fill)['fill']), l]
    if g is None: return [solid(css(fill)['fill'])]
    ext, size = desc(g, 'ExternalGraphic'), float(''.join(desc(g, 'Size').itertext()).strip())
    if ext is not None:
        name = os.path.basename(desc(ext, 'OnlineResource').get('{http://www.w3.org/1999/xlink}href'))
        if name.startswith('Phko'): return [tile('dots', '#0080ff' if '100_50' in name else '#000000', *([1.15, 1.19] if SET == '100k' else []))]
        if name.startswith('Pkivikko') and SET == '100k':
            return [tile('boulders', '#666666', 1.32, 1.04) if name.endswith('_60.svg') else tile('boulders', '#000000', 1.47)]
        if name.startswith('Pkivikko'): return [tile('boulders', '#666666' if name.endswith('_60.svg') else '#000000', 1.6)] if SET != '10k' else [tile('quarry', '#666666') if name.endswith('_60.svg') else tile('boulders', '#000000')]
        if name.startswith('Psoist') and SET != '10k': return [dashes('#333333')]
        if name.startswith('Psoist'): return [dashes(re.search(r'fill:(#\w+)', open(os.path.join(SRC, 'styles', S['svg'], name)).read()).group(1))]
        path, ratio = svg(name)
        return [svg_fill(path, size * ratio)]
    mark = desc(g, 'Mark')
    kind = desc(mark, 'WellKnownName').text.strip()
    st = css(desc(mark, 'Stroke'))
    if kind == 'shape://horline': return [hatch(dict(st, **{'stroke-width': float(st['stroke-width']) - S.get('wider', 0)}), 0, size)]
    if kind == 'shape://slash': return [hatch(dict(st, **{'stroke-width': S['slash'] - S.get('wider', 0)}) if 'slash' in S else st, 45, size / math.sqrt(2))]
    if kind in ('square', 'circle'):
        inner = size - float(st['stroke-width'])
        m = QgsSimpleMarkerSymbolLayer(Qgis.MarkerShape.Square if kind == 'square' else Qgis.MarkerShape.Circle, inner)
        if SET == '100k': m = QgsSimpleMarkerSymbolLayer(Qgis.MarkerShape.Square, 16)      # orchards, squares now
        m.setColor(QColor('#32c232' if SET == '100k' else css(desc(mark, 'Fill'))['fill'])); m.setStrokeStyle(Qt.PenStyle.NoPen); m.setSizeUnit(MU)
        return [markers(QgsMarkerSymbol([m]), size, size)]
    raise ValueError(kind)

def line_layers(sym):
    st = desc(sym, 'Stroke')
    c, gs, geom = css(st), desc(st, 'GraphicStroke', 'Graphic'), desc(sym, 'Geometry')
    if gs is not None:       # ticks on the right-hand side of cliffs and slopes
        size = float(''.join(desc(gs, 'Size').itertext()).strip())
        name = os.path.basename(desc(gs, 'ExternalGraphic', 'OnlineResource').get('{http://www.w3.org/1999/xlink}href'))
        path, ratio = svg(name)
        m = QgsSvgMarkerSymbolLayer(path, size * ratio); m.setSizeUnit(MU)
        interval = sum(map(float, c['stroke-dasharray'].split()))
        if SET != '10k':       # shorter and closer now; plain strokes, because QGIS skips SVG symbols under one pixel wide
            slope = 'luiska' in name
            length, interval = 17 if slope else 21 if SET == '50k' else 42, interval - 10
            m = QgsSimpleMarkerSymbolLayer(Qgis.MarkerShape.Line, length)
            m.setStrokeColor(QColor('#7c3900' if slope else '#000000')); m.setStrokeWidth(4.5 if SET == '50k' else 8); m.setStrokeWidthUnit(MU)
            m.setSizeUnit(MU); m.setOffset(QPointF(0, length / 2)); m.setOffsetUnit(MU)
        l = QgsMarkerLineSymbolLayer(True, interval)
        l.setIntervalUnit(MU); l.setSubSymbol(QgsMarkerSymbol([m]))
        return [l]
    if geom is not None:     # buffer(line, r): draws both edges
        r = float(kids(kids(geom)[0])[1].text)
        out = []
        for off in (r, -r):
            l = pen(c); l.setOffset(off); l.setOffsetUnit(MU); out.append(l)
        return out
    return [pen(c)]

def point_layers(sym):
    g, geom = desc(sym, 'Graphic'), desc(sym, 'Geometry')
    size, ext = float(''.join(desc(g, 'Size').itertext()).strip()), desc(g, 'ExternalGraphic')
    if ext is None:
        square = desc(g, 'Mark', 'WellKnownName').text.strip() == 'square'
        m = QgsSimpleMarkerSymbolLayer(Qgis.MarkerShape.Square if square else Qgis.MarkerShape.Circle, size)
        m.setColor(QColor(css(desc(g, 'Mark', 'Fill'))['fill'])); m.setStrokeStyle(Qt.PenStyle.NoPen); m.setSizeUnit(MU)
        if desc(g, 'Rotation') is not None:
            m.setDataDefinedProperty(QgsSymbolLayer.Property.Angle, QgsProperty.fromExpression(f"coalesce({expr(kids(desc(g, 'Rotation'))[0])}, 0)"))
        return [m]
    name = os.path.basename(desc(ext, 'OnlineResource').get('{http://www.w3.org/1999/xlink}href'))
    if SET == '50k' and name == 'Sslp.svg':     # pylons are dots now
        m = QgsSimpleMarkerSymbolLayer(Qgis.MarkerShape.Circle, 20)
        m.setColor(QColor('#000000')); m.setStrokeStyle(Qt.PenStyle.NoPen); m.setSizeUnit(MU)
        return [m]
    if SET == '50k' and name == 'Smasto.svg': size *= 1.15
    path, ratio = svg(name)
    m = QgsSvgMarkerSymbolLayer(path, size * ratio)
    m.setSizeUnit(MU); m.setOffsetUnit(MU)
    rot = desc(g, 'Rotation')
    ang = expr(kids(rot)[0]) if rot is not None else None
    if ang: m.setDataDefinedProperty(QgsSymbolLayer.Property.Angle, QgsProperty.fromExpression(f'coalesce({ang}, 0)'))
    if geom is not None:
        ox, oy = [expr(x) for x in kids(kids(geom)[0])[1:3]]
        if 'Shmr.svg' in ''.join(desc(ext, 'OnlineResource').attrib.values()): oy = '2'   # cemetery cross, moved since 2018
        try: off = (float(ox), -float(oy))          # SLD y is up, QGIS y is down
        except ValueError:                          # distance along the symbol's own axis
            off = (0, -float(re.search(r'([\d.]+)\)?$', oy).group(1)))
        else:
            if ang and any(off):                    # SLD offsets are not rotated with the symbol, QGIS ones are
                a = f'radians(coalesce({ang}, 0))'
                x, y = off
                m.setDataDefinedProperty(QgsSymbolLayer.Property.Offset, QgsProperty.fromExpression(
                    f"to_string({x}*cos({a}) + {y}*sin({a})) || ',' || to_string({y}*cos({a}) - {x}*sin({a}))"))
        if SET == '100k' and name == 'Smasto.svg': off = (off[0], off[1] - 10)          # moved since 2018
        m.setOffset(QPointF(*off))
    return [m]

def load(style):
    root = etree.parse(os.path.join(SRC, 'styles', style + '.sld'), etree.XMLParser(recover=True)).getroot()
    for i, fts in enumerate(root.iter('{*}FeatureTypeStyle')):
        for rule in fts.iterfind('{*}Rule'):
            lo = float(rule.findtext('{*}MinScaleDenominator') or 0)
            hi = float(rule.findtext('{*}MaxScaleDenominator') or 1e9)
            if not lo <= SCALE < hi and not lo == hi: continue   # one 1:50 000 rule has an empty range by mistake
            syms = [x for x in kids(rule) if ln(x) in ('PolygonSymbolizer', 'LineSymbolizer', 'PointSymbolizer')]
            if syms: yield i, rule, syms

# The SLD tests digits of the elevation text; the same thing written as arithmetic (values are mm)
CONTOUR = {0: '"korkeusarvo" % 20000 = 0', 1: '"korkeusarvo" % 5000 = 0', 2: '"korkeusarvo" % 5000 <> 0'}

CONTOUR_50K = {0: '"korkeusarvo" >= 20000 AND "korkeusarvo" % 20000 = 0', 1: '"korkeusarvo" % 5000 = 0 AND "korkeusarvo" % 20000 <> 0'}

def build(style, codes=None, buffered=False, group=None, polygon=False, table=None):
    root = QgsRuleBasedRenderer.Rule(None)
    seen, geom = set(), None
    for level, rule, syms in load(style):
        f = desc(rule, 'Filter')
        text = (CONTOUR if SET == '10k' else CONTOUR_50K)[level] if 'korkeuskayra' in style else re.sub(r'\s+', ' ', expr(f)) if f is not None else ''
        if SET == '100k': text = text.replace('"kohdeluokk" = 84115', '"kohdeluokk" IN (84115, 84116)')     # municipal borders, new code
        if codes is not None and not any(re.search(rf'"kohdeluokka?" (= |IN \(){c}\b', text) for c in codes): continue
        g = re.search(r'"kohderyhma" = (\d+)', text)
        if group and g and int(g.group(1)) != group: continue
        kind = ln(syms[0])
        make = {'PolygonSymbolizer': fill_layers, 'LineSymbolizer': line_layers, 'PointSymbolizer': point_layers}[kind]
        layers = [l for s in syms for l in (MAKE[ln(s)] if polygon else make)(s)]
        if polygon: kind = 'PolygonSymbolizer'        # area tables also have separate rules for their outlines
        if 'tiet_pinnalla' in style:         # under construction (1) and closed (4) are grey now
            text = text.replace('"valmiusaste" = 1', '"valmiusaste" IN (1, 4)')
            if 'valmiusaste' not in text:
                for l in layers:
                    l.setDataDefinedProperty(QgsSymbolLayer.Property.StrokeColor, QgsProperty.fromExpression(
                        f"if(\"valmiusaste\" IN (1, 4), '#999999', '{l.color().name()}')"))
        if '_tiet_' in style and '"valmiusaste" IN (1' in text:
            for l in layers:
                if l.color().name() != '#ffffff': l.setColor(QColor('#999999'))
            if SET == '50k': layers = [pen(dict(css(desc(syms[0], 'Stroke')), **{'stroke': '#999999', 'stroke-dasharray': '40 20', 'stroke-dashoffset': '0', 'stroke-linecap': 'butt'}))]
        if kind == 'PointSymbolizer' and style.endswith('_kirkko'):      # symbol in the middle of a building
            c = QgsCentroidFillSymbolLayer(); c.setSubSymbol(QgsMarkerSymbol(layers)); layers = [c]; kind = 'PolygonSymbolizer'
        if buffered:
            g = QgsGeometryGeneratorSymbolLayer.create({'geometryModifier': BAND.format(w=160.0 if SET == '100k' and 84111 in codes else S['band']), 'SymbolType': 'Fill'})
            g.setSubSymbol(QgsFillSymbol(layers)); layers = [g]; kind = 'LineSymbolizer'
        # planned/under-construction roads etc. share codes; nothing to merge, just avoid exact repeats
        key = (text, level, str([l.properties() for l in layers]))
        if key in seen: continue
        seen.add(key)
        for l in layers: l.setRenderingPass(level)
        if SET == '10k' and '"kohdeluokka" = 44211' in text: layers[-1].setCustomDashVector([1, 18])  # fence dots, denser now than in the SLD
        sym = {'PolygonSymbolizer': QgsFillSymbol, 'LineSymbolizer': QgsLineSymbol, 'PointSymbolizer': QgsMarkerSymbol}[kind](layers)
        title = (rule.findtext('{*}Title') or '').strip()
        if '\ufffd' in title or 'ï¿½' in title or not title:
            title = ' '.join(dict.fromkeys(re.findall(r'"kohdeluokka?" = (\d+)', text))) or style
        root.appendChild(QgsRuleBasedRenderer.Rule(sym, 0, 0, text, title))
        geom = 'Polygon' if kind == 'PolygonSymbolizer' else 'LineString' if kind == 'LineSymbolizer' else 'Point'
    extra = ADDITIONS.get(style, [])
    if isinstance(extra, dict): extra = extra.get(table, [])
    for level, text, title, c in extra:
        l = pen(c); l.setRenderingPass(level); geom = 'LineString'
        root.appendChild(QgsRuleBasedRenderer.Rule(QgsLineSymbol([l]), 0, 0, text, title))
    if not root.children(): return None, None
    r = QgsRuleBasedRenderer(root)
    r.setUsingSymbolLevels(True)
    return r, geom

MAKE = {'PolygonSymbolizer': fill_layers, 'LineSymbolizer': line_layers, 'PointSymbolizer': point_layers}

def stones(style, code):
    """The SLD thins stones out with GeoServer's PointStacker; the current raster shows them all, slightly smaller."""
    (_, rule, syms), = load(style)
    sym = QgsMarkerSymbol(point_layers(syms[0]))
    if not style.endswith(('harvalouhikko_yleistys', 'vedenpinnassakivi_yleistys')): sym.setSize(sym.size() * 0.8)
    if '_vedenpaallakivi' in style or '_kivi_' in style: sym.symbolLayer(0).setOffset(QPointF(0, -12))    # stands on the point
    if '_vedenalainenkivi' in style: sym.symbolLayer(0).setOffset(QPointF(0, 12))                        # hangs from it
    root = QgsRuleBasedRenderer.Rule(None)
    root.appendChild(QgsRuleBasedRenderer.Rule(sym, 0, 0, f'"kohdeluokka" = {code}' if code else '', rule.findtext('{*}Title').strip()))
    return QgsRuleBasedRenderer(root)

# --- labels ---------------------------------------------------------------------------------------
GREEN = '72201,72202,72301,72302,72303,72304,72401,72402,72403,72404,72501,72502,72601,72603,72604,72701,72702,72801,72802'
BLUE, WATER = "'#0080ff'", '#80ffff'
LABELS = {   # table: (colour expression, halo colour or None, extra filter)
 'korkeuskayrankorkeusarvo': ("'#ab5700'", '#ffffff', ''),
 'syvyyskayransyvyysarvo': (BLUE, WATER, ''),
 'syvyyspiste': (BLUE, WATER, ''),
 'kolmiopiste': ("'#000000'", '#ffffff', ''),
 'korkeuskiintopiste': ("'#000000'", '#ffffff', ''),
 'valtakunnanrajapyykki': ("'#000000'", '#ffffff', ''),
 'savupiipunkorkeus': ("'#000000'", '#ffffff', ''),
 'mastonkorkeus': ("'#000000'", '#ffffff', ''),
 'selite': (f"CASE WHEN \"kohdeluokka\" IN ({GREEN}) THEN '#00b300' WHEN \"kohdeluokka\" IN (62102,62202,82202) THEN '#8000ff' ELSE '#000000' END",
            '#ffffff', '"kohdeluokka" NOT IN (82102,82302,82402,85100,95302' + (',82202)' if SET == '10k' else ')')),
 'vedenpinnankorkeusluku': (BLUE, '#ffffff', ''),
 'tienroteksti': ("'#cc00ff'", '#ffffff', ''),
 'vesikulkuvaylanteksti': ("'#000000'", WATER, ''),
 'paikannimi': (f"CASE WHEN \"kohdeluokka\" IN ({GREEN}) THEN '#00b300' WHEN \"kirjasinvarikoodi\" = 20 THEN '#0080ff' ELSE '#000000' END",
                '#ffffff', ''),
}

def labeling(table):
    color, halo, extra = LABELS[table]
    s = QgsPalLayerSettings()
    s.fieldName = 'teksti'
    f = QgsTextFormat()
    font = f.font(); font.setFamily('Arial'); f.setFont(font)
    f.setFamilies(['Liberation Sans', 'Helvetica'])
    f.setSize(40); f.setSizeUnit(MU)
    if halo:
        b = QgsTextBufferSettings()
        b.setEnabled(True); b.setSize(S['halo']); b.setSizeUnit(MU); b.setColor(QColor(halo)); f.setBuffer(b)
    s.setFormat(f)
    s.placement = Qgis.LabelPlacement.OverPoint
    s.placementSettings().setOverlapHandling(Qgis.LabelOverlapHandling.AllowOverlapAtNoCost)
    s.obstacleSettings().setIsObstacle(False)
    P, p = QgsPalLayerSettings.Property, QgsPropertyCollection()
    def dd(k, e): p.setProperty(k, QgsProperty.fromExpression(e))
    # All placement comes from the data: dx/dy in mm, suunta in 1/10000 rad, kirjasinkoko in roughly 1/4.3 m.
    # Size, tracking and the italic shift were calibrated against the published raster.
    dd(P.PositionX, '$x + coalesce("dx", 0) / 1000.0 + if("kirjasinkallistuskulma" > 0, ' + str(S['italic']) + ', 0)')
    dd(P.PositionY, '$y + coalesce("dy", 0) / 1000.0')
    dd(P.LabelRotation, '-degrees(coalesce("suunta", 0) / 10000.0)')
    dd(P.Hali, "'Left'"); dd(P.Vali, "'Base'")
    dd(P.Size, f'coalesce("kirjasinkoko", 175) / {S["text"]}')
    dd(P.Color, color)
    dd(P.FontLetterSpacing, f'coalesce("kirjasinkoko", 175) / {S["text"]} * (coalesce("kirjasinvalyskerroin", 7) - {S.get("track", 8.5)}) / 100.0')
    dd(P.Family, "CASE WHEN \"kirjasinkallistuskulma\" < 0 THEN 'MTK Takakeno' ELSE 'Arial' END")
    dd(P.Bold, '"kirjasintyyppikoodi" = 20')
    dd(P.Italic, '"kirjasinkallistuskulma" > 0')
    s.setDataDefinedProperties(p)
    # kohderyhma 62 holds the placements for the 1:50 000 map, the others those for 1:10 000
    rule = QgsRuleBasedLabeling.Rule(s); rule.setFilterExpression(S.get('label_filter', 'TRUE') + (f' AND {extra}' if extra else ''))
    root = QgsRuleBasedLabeling.Rule(None); root.appendChild(rule)
    return QgsRuleBasedLabeling(root)

# --------------------------------------------------------------------------------------------------
def names_100k():
    """KarttanimiPiste: position is the baseline start, sizes are metres on the ground."""
    base = labeling('paikannimi')           # keep a reference: QGIS frees the rules with it
    s = QgsPalLayerSettings(base.rootRule().children()[0].settings()); s.fieldName = 'text'
    P, p = QgsPalLayerSettings.Property, QgsPropertyCollection(s.dataDefinedProperties())
    def dd(k, e): p.setProperty(k, QgsProperty.fromExpression(e))
    dd(P.PositionX, '$x + if("textslant" > 0, ' + str(S['italic']) + ', 0)'); dd(P.PositionY, '$y')
    # textdirect is a second point on the baseline, "x;y", or just ";" for level text
    dx, dy = (f"(to_real(array_get(string_to_array(\"textdirect\", ';'), {i})) - {v})" for i, v in enumerate(('$x', '$y')))
    dd(P.LabelRotation, f"if(length(\"textdirect\") > 1, -degrees(atan2({dy}, {dx})), 0)")
    dd(P.Size, f'"textsize" / {S["text"]}'); dd(P.FontLetterSpacing, f'"textsize" * {-S["track"]} / 100.0')
    dd(P.Color, "if(\"textcolour\" = 20, '#0073e6', '#000000')")
    dd(P.Family, "if(\"textslant\" < 0, 'MTK Takakeno', 'Arial')"); dd(P.Bold, '"textfont" = 20'); dd(P.Italic, '"textslant" > 0')
    s.setDataDefinedProperties(p)
    rule = QgsRuleBasedLabeling.Rule(s); top = QgsRuleBasedLabeling.Rule(None); top.appendChild(rule)
    return QgsRuleBasedLabeling(top)

def write(order, table, suffix, geom, renderer, labels=None):
    lyr = QgsVectorLayer(f'{geom}?crs=EPSG:3067', table, 'memory')
    lyr.setRenderer(renderer)
    if labels: lyr.setLabeling(labels); lyr.setLabelsEnabled(True)
    lyr.setScaleBasedVisibility(True); lyr.setMinimumScale(MIN_SCALE); lyr.setMaximumScale(0)
    name = f'{len(order) + 1:03d}_{table}' + (f'__{suffix}' if suffix else '') + '.qml'
    cats = QgsMapLayer.StyleCategories(QgsMapLayer.Symbology | QgsMapLayer.Labeling | QgsMapLayer.Rendering)
    msg, ok = lyr.saveNamedStyle(os.path.join(OUT, name), cats)
    assert ok, msg
    order.append({'table': table, 'qml': name})

def main():
    app = QgsApplication([], False); app.initQgis()
    os.makedirs(OUT, exist_ok=True)
    order, empty = [], []
    text = open(os.path.join(SRC, 'layergroups', S['group']), encoding='utf-8').read()
    pairs = (re.findall(r'<layer>(?:mtkshp100k:)?(\S+?)</layer><style>(\S+?)</style>', text) or
             re.findall(r'<name>mtk:(\S+?)</name>.*?<name>(\S+?)</name>', text))
    for table, style in pairs:
        if table in SKIP or style.endswith('_avaus'): continue        # _avaus: halo pass, QGIS draws both at once
        renderer = labels = None
        if table.startswith('karttanimi'):
            table, labels, geom, suffix, renderer = 'karttanimipiste', names_100k(), 'Point', 'teksti', QgsNullSymbolRenderer()
        elif table.endswith('_25000') or 'merkkikohtainen' in style:
            table = re.sub('_[25]\\w000$', '', table); labels, geom, suffix = labeling(table), 'Point', 'teksti'
            renderer = QgsNullSymbolRenderer()
        else:
            suffix = style.replace(PREFIX, '').strip('_')
            if table.endswith(BUFFER):
                name = re.sub(r'(_[a-z]+)?_buffer(_view)?$', '', table)
                table, suffix = BUFFER_TABLE.get(name, name), 'vyohyke'
                renderer, geom = build(style, BUFFER_CODES[name], buffered=True)
            else:
                shared = style in (PREFIX, PREFIX + '_symbolit', PREFIX + '_pintaalayleistykset') or SET == '100k' and table in CODES
                view, table = table, VIEWS.get(table, table) if SET != '100k' else table
                if style.endswith('_yleistys'): renderer, geom = stones(style, STONES.get(view)), 'Point'
                else: renderer, geom = build(style, CODES.get(table, []) if shared else None, group=GROUP.get(table),
                                             polygon=SET == '100k' and table.endswith('alue'), table=table)
        if renderer is None: empty.append((table, style)); continue
        if table == 'taajamaalue':     # built-up areas cover rock now, but not the other land classes
            rock, _ = build(style, CODES['kallio'], polygon=True)
            write(order, 'm100_maaalue', 'kallio', 'Polygon', rock)
        if SET == '100k': table = 'm100_' + table
        if table == 'm100_liikennealue':          # harbour areas, newer than the 2018 SLD
            renderer.rootRule().appendChild(QgsRuleBasedRenderer.Rule(QgsFillSymbol([solid('#e6e6e6')]), 0, 0, '"kohdeluokk" = 32470', 'Satama-alue'))
        write(order, table, suffix, geom, renderer, labels)
        for extra, color in AFTER.get(table, []):
            write(order, extra, '', 'Polygon', QgsSingleSymbolRenderer(QgsFillSymbol([solid(color)])))
    json.dump(order, open(os.path.join(OUT, 'order.json'), 'w'), indent=1)
    print(len(order), 'styles written; no rules for:', empty)

main()
