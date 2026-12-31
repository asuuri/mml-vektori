#!/usr/bin/env python3
"""Build the backslanted font used for water names (Liberation Sans slanted -15 deg).

Usage: build_font.py LiberationSans-Regular.ttf LiberationSans-Bold.ttf OUTDIR
Liberation Sans is under the SIL OFL 1.1, which requires derived fonts to be renamed.
"""
import math, os, sys
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen

FAMILY = 'MTK Takakeno'
for path, style in ((sys.argv[1], 'Regular'), (sys.argv[2], 'Bold')):
    font = TTFont(path)
    glyphs, glyf = font.getGlyphSet(), font['glyf']
    skew = (1, 0, -math.tan(math.radians(15)), 1, 0, 0)
    new = {}
    for name in font.getGlyphOrder():
        rec, pen = DecomposingRecordingPen(glyphs), TTGlyphPen(None)
        glyphs[name].draw(rec)
        rec.replay(TransformPen(pen, skew))
        new[name] = pen.glyph()
    for name, g in new.items():
        glyf[name] = g
        g.recalcBounds(glyf)
        font['hmtx'][name] = (font['hmtx'][name][0], getattr(g, 'xMin', 0) or 0)
    for tag in ('fpgm', 'prep', 'cvt ', 'hdmx', 'VDMX', 'LTSH', 'gasp', 'DSIG', 'GPOS', 'GSUB', 'GDEF', 'kern'):
        if tag in font:
            del font[tag]
    ps = FAMILY.replace(' ', '') + '-' + style
    keep = {0, 13, 14}
    font['name'].names = [n for n in font['name'].names if n.nameID in keep]
    for nid, text in ((1, FAMILY), (2, style), (3, ps), (4, f'{FAMILY} {style}'), (5, 'Version 1.0'), (6, ps)):
        font['name'].setName(text, nid, 3, 1, 0x409)
        font['name'].setName(text, nid, 1, 0, 0)
    font.save(os.path.join(sys.argv[3], ps + '.ttf'))
