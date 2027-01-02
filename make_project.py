#!/usr/bin/env python3
"""Create a QGIS project that shows Maastotietokanta and Maastokartta 1:100 000 vector data as the raster Maastokartta.

Usage: python3 make_project.py [--scale 10k|50k|100k] [--theme light|dark] [--center E,N] OUTPUT.qgz DATA [MORE DATA ...]

--scale takes one map or several separated by commas, e.g. 10k,50k,100k, which puts them in one project
that changes from one to the next as you zoom. 10k is the default and "both" means 10k,50k.

--theme dark is a dim map for a drone ground station: obstacles in amber, restricted areas in red.

--center E,N is where the project opens, in ETRS-TM35FIN metres. The default is Lahti, or the middle of the
data if the data does not reach there.

DATA for 10k and 50k: Maastotietokanta as GeoPackage. For 100k: the map sheets of Maastokartta (vector)
1:100 000, as downloaded (L41.zip) or unpacked (folders). They are joined into one GeoPackage next to
the project, OUTPUT_100k.gpkg.
"""
import argparse, glob, json, os, re, sys, zipfile
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
from qgis.PyQt.QtGui import QColor
from qgis.PyQt.QtXml import QDomDocument
from qgis.core import (QgsApplication, QgsCoordinateReferenceSystem, QgsMapLayer, QgsPointXY, QgsProject,
                       QgsProviderRegistry, QgsRectangle, QgsReferencedRectangle, QgsVectorLayer)

# the same table goes by different names in MML's GeoPackage files and in its OGC API
ALIASES = {'satamaalue': 'satama'}

STYLES = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'styles')
DARK = '#14181d'     # land in the dark styles
SETS = ['10k', '50k', '100k']
SWITCH = {('10k', '50k'): 30000, ('10k', '100k'): 50000, ('50k', '100k'): 80000}    # where a combined project changes maps
LAHTI = (427000, 6762000)     # where projects open by default

def find_sheets(path):
    """Shapefiles of the 1:100 000 product in a zip or folder -> [(table, path for GDAL)]"""
    if path.lower().endswith('.zip'):
        files = ['/vsizip/' + path + '/' + n for n in zipfile.ZipFile(path).namelist()]
    else:
        files = glob.glob(os.path.join(glob.escape(path), '**', '*'), recursive=True)
    found = [(re.match(r'[A-Z]\d\d_(\w+)\.shp$', os.path.basename(f), re.I), f) for f in files]
    return sorted(('m100_' + m.group(1).lower(), f) for m, f in found if m)

def join_sheets(shapefiles, out):
    from osgeo import gdal
    gdal.UseExceptions()
    if os.path.exists(out): os.remove(out)
    made = set()
    for table, f in shapefiles:
        kind = ('-nlt', 'PROMOTE_TO_MULTI')
        gdal.VectorTranslate(out, f, options=['-f', 'GPKG', '-nln', table, '-a_srs', 'EPSG:3067', *kind,
                                              *(['-append', '-update', '-addfields'] if table in made else ['-update'] if made else [])])
        made.add(table)

def styled_layer(uri, qml, scale):
    text = open(qml, encoding='utf-8').read()
    name = os.path.basename(qml)[:-4]
    layer = QgsVectorLayer(uri, name, 'ogr')
    fields = layer.fields().names()
    if 'kohderyhma' in text and 'kohderyhma' not in fields:
        # The whole-country GeoPackage lacks this column. Its tables hold one group each, except that some texts
        # have two placements with the same mtk_id: the first is for 1:10 000 and the second for 1:50 000.
        text = re.sub(r'&quot;kohderyhma&quot; (=|&lt;(?:&gt;|>)) \d+', 'TRUE', text)
        if '<labeling' in text and {'id', 'mtk_id'} <= set(fields):
            registry = QgsProviderRegistry.instance()
            parts = registry.decodeUri('ogr', uri)
            pick = 'max' if scale == '50k' else 'min'
            parts['subset'] = f'"id" IN (SELECT {pick}("id") FROM "{parts["layerName"]}" GROUP BY "mtk_id")'
            layer = QgsVectorLayer(registry.encodeUri('ogr', parts), name, 'ogr')
    # not loadNamedStyle: it prefers the default styles that MML stores in the whole-country GeoPackage
    doc = QDomDocument()
    doc.setContent(text)
    ok, msg = layer.importNamedStyle(doc)
    if not (layer.isValid() and ok): sys.exit(f'{qml}: {msg or "cannot read " + uri}')
    return layer

def make_project(out, files, styles=None, scale='10k', theme='light', center=None):
    """styles: folder to use instead of the one that belongs to the scale; center: (E, N) where the project opens"""
    names = SETS[:2] if scale == 'both' else [s for s in SETS if s in scale.split(',')]
    sets = [('', styles)] if styles else [(s, os.path.join(STYLES, s + ('-dark' if theme == 'dark' else ''))) for s in names]
    project = QgsProject.instance()
    project.clear()
    if theme == 'dark': project.setBackgroundColor(QColor(DARK))
    project.setCrs(QgsCoordinateReferenceSystem('EPSG:3067'))
    files = [os.path.abspath(f) for f in files]
    for f in files:
        if not os.path.exists(f): sys.exit(f'File not found: {f}')
    sheets = {f: find_sheets(f) for f in files if os.path.isdir(f) or f.lower().endswith('.zip')}
    for f, found in sheets.items():
        if not found: sys.exit(f'No 1:100 000 map sheet in {f}')
    if sheets:
        joined = os.path.splitext(os.path.abspath(out))[0] + '_100k.gpkg'
        join_sheets([x for found in sheets.values() for x in found], joined)
        files = [f for f in files if f not in sheets] + [joined]
    tables = {}
    for f in files:
        for sub in QgsProviderRegistry.instance().querySublayers(f):
            tables.setdefault(sub.name(), sub.uri())
    extent, missing, layers = QgsRectangle(), set(), []
    for i, (name, folder) in enumerate(sets):
        group = project.layerTreeRoot()
        if len(sets) > 1: group = group.addGroup(f'Maastokartta 1:{name[:-1]} 000')
        added = []
        for item in json.load(open(os.path.join(folder, 'order.json'), encoding='utf-8')):    # bottom of the map first
            t = item['table']
            if t not in tables: t = ALIASES.get(t, t)
            if t not in tables: missing.add(t); continue
            layer = styled_layer(tables[t], os.path.join(folder, item['qml']), name)
            if i > 0: layer.setMaximumScale(SWITCH[sets[i - 1][0], name])            # not when zoomed in closer than this
            if i + 1 < len(sets): layer.setMinimumScale(SWITCH[name, sets[i + 1][0]])
            added.append(layer)
            if layer.featureCount() != 0: extent.combineExtentWith(layer.extent())
        for layer in reversed(added):
            project.addMapLayer(layer, False)
            group.addLayer(layer).setExpanded(False)
        if len(sets) > 1: group.setExpanded(False)
        layers += added
    if not layers: sys.exit('None of the files contain the tables this map needs')
    # open at about the scale of the smallest-scale map: nothing is drawn when zoomed out to all of the data
    middle = QgsPointXY(*(center or LAHTI))
    if not center and not extent.contains(middle): middle = extent.center()
    metres = int((names[-1] if names else '10k')[:-1]) * 1000
    view = QgsRectangle.fromCenterAndSize(middle, 0.3 * metres, 0.2 * metres)        # 30 x 20 cm on the screen
    project.viewSettings().setDefaultViewExtent(QgsReferencedRectangle(view, project.crs()))
    if not project.write(os.path.abspath(out)): sys.exit(project.error())
    return layers, sorted(missing)

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, usage=argparse.SUPPRESS)
    p.add_argument('--scale', default='10k', help='which map or maps to make')
    p.add_argument('--theme', choices=['light', 'dark'], default='light')
    p.add_argument('--center', metavar='E,N', help='where the project opens (default: Lahti)')
    p.add_argument('output', metavar='OUTPUT.qgz')
    p.add_argument('data', metavar='DATA', nargs='+')
    args = p.parse_args()
    if args.scale != 'both' and not set(args.scale.split(',')) <= set(SETS): p.error(f'--scale: choose from {", ".join(SETS)}')
    try:
        center = tuple(float(x) for x in args.center.split(',')) if args.center else None
        if center and len(center) != 2: raise ValueError
    except ValueError:
        p.error('--center: give two numbers, such as 427000,6762000')
    app = QgsApplication([], False)
    app.initQgis()
    layers, missing = make_project(args.output, args.data, scale=args.scale, theme=args.theme, center=center)
    print(f'{args.output}: {len(layers)} layers')
    if missing: print('Tables not found in the data (left out):', ', '.join(missing))
