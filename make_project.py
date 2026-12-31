#!/usr/bin/env python3
"""Create a QGIS project that shows Maastotietokanta data as the 1:10 000 or 1:50 000 Maastokartta.

Usage: python3 make_project.py [--scale 10k|50k|both] OUTPUT.qgz DATA.gpkg [MORE.gpkg ...]

10k (default) is shown at 1:30 000 and closer, 50k at 1:150 000 and closer. "both" puts the two in one
project and switches between them at 1:30 000.
"""
import argparse, json, os, sys
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
from qgis.core import (QgsApplication, QgsCoordinateReferenceSystem, QgsMapLayer, QgsProject, QgsProviderRegistry,
                       QgsRectangle, QgsReferencedRectangle, QgsVectorLayer)

# the same table goes by different names in MML's GeoPackage files and in its OGC API
ALIASES = {'satamaalue': 'satama'}

STYLES = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'styles')
SWITCH = 30000    # scale at which a combined project changes from one map to the other

def make_project(out, files, styles=None, scale='10k'):
    """styles: folder to use instead of the one that belongs to the scale"""
    sets = [('', styles)] if styles else [(s, os.path.join(STYLES, s)) for s in (('10k', '50k') if scale == 'both' else (scale,))]
    project = QgsProject.instance()
    project.clear()
    project.setCrs(QgsCoordinateReferenceSystem('EPSG:3067'))
    tables = {}
    for f in files:
        f = os.path.abspath(f)
        if not os.path.exists(f): sys.exit(f'File not found: {f}')
        for sub in QgsProviderRegistry.instance().querySublayers(f):
            tables.setdefault(sub.name(), sub.uri())
    extent, missing, layers = QgsRectangle(), set(), []
    for name, folder in sets:
        group = project.layerTreeRoot()
        if len(sets) > 1: group = group.addGroup(f'Maastokartta 1:{name[:-1]} 000')
        added = []
        for item in json.load(open(os.path.join(folder, 'order.json'), encoding='utf-8')):    # bottom of the map first
            t = item['table']
            if t not in tables: t = ALIASES.get(t, t)
            if t not in tables: missing.add(t); continue
            layer = QgsVectorLayer(tables[t], item['qml'][:-4], 'ogr')
            msg, ok = layer.loadNamedStyle(os.path.join(folder, item['qml']))
            if not ok: sys.exit(f'{item["qml"]}: {msg}')
            if len(sets) > 1 and name == '50k': layer.setMaximumScale(SWITCH)     # not when zoomed in closer than this
            added.append(layer)
            if layer.featureCount() != 0: extent.combineExtentWith(layer.extent())
        for layer in reversed(added):
            project.addMapLayer(layer, False)
            group.addLayer(layer).setExpanded(False)
        if len(sets) > 1: group.setExpanded(False)
        layers += added
    if not layers: sys.exit('None of the files contain Maastotietokanta tables')
    project.viewSettings().setDefaultViewExtent(QgsReferencedRectangle(extent, project.crs()))
    if not project.write(os.path.abspath(out)): sys.exit(project.error())
    return layers, sorted(missing)

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, usage=argparse.SUPPRESS)
    p.add_argument('--scale', choices=['10k', '50k', 'both'], default='10k', help='which map to make')
    p.add_argument('output', metavar='OUTPUT.qgz')
    p.add_argument('data', metavar='DATA.gpkg', nargs='+')
    args = p.parse_args()
    app = QgsApplication([], False)
    app.initQgis()
    layers, missing = make_project(args.output, args.data, scale=args.scale)
    print(f'{args.output}: {len(layers)} layers')
    if missing: print('Tables not found in the data (left out):', ', '.join(missing))
