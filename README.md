# Maastokartta 1:10 000 and 1:50 000 styles for QGIS

Makes the National Land Survey of Finland's open vector data (Maastotietokanta) look like the
1:10 000 and 1:50 000 raster Maastokartta. See `preview.png` and `preview-50k.png`: raster on the left,
these styles on the right.

## Use

1. Download Maastotietokanta as **GeoPackage** (whole country, municipality or free area):
   <https://asiointi.maanmittauslaitos.fi/karttapaikka/tiedostopalvelu/maastotietokanta>
2. Install the two fonts in `fonts/` (backslanted lettering for water names), then restart QGIS.
   Without them, water names are drawn in an ordinary font.
3. Create a project. Several files can be given if the tables are split between them:

       python3 make_project.py --scale both maastokartta.qgz DATA.gpkg [MORE.gpkg ...]

   | `--scale` | map | visible |
   |---|---|---|
   | `10k` (default) | 1:10 000 | 1:30 000 and closer |
   | `50k` | 1:50 000 | 1:150 000 and closer |
   | `both` | both in one project | changes from one to the other at 1:30 000 |

4. Open `maastokartta.qgz` in QGIS and zoom in.

Use the project rather than loading styles by hand: the map depends on the drawing order, and some
tables (roads, railways, boundaries) are drawn several times. Single styles are in `styles/10k/`
and `styles/50k/`, numbered from the bottom of the map to the top; symbols are embedded in the files.

## Differences from the raster

- Phase of dashes and fill patterns differs. Printed-sheet coordinate crosses are left out.
- Label size and spacing were calibrated by measurement and are within a few metres.
- The raster can show older data than the vector files. Many sea marks, for example, are on the raster but
  not in the vector data.
- Not compared against the raster, because the test areas had none:
  - both scales: most sea marks and buoys, shooting areas, pipelines, light rail (drawn like trams), some rarer point symbols
  - 1:10 000 only: national border
  - 1:50 000 only: depth contours beyond 10 m, wind turbines, water towers, tunnel mouths

  Apart from light rail, these follow MML's own style definitions.
- The source repository also has 1:100 000, 1:250 000 and 1:500 000, which are not covered here. They use
  other data products.

## Rebuilding

    git clone https://github.com/nlsfi/geoserver-configurations
    python3 tools/build_styles.py geoserver-configurations styles

`build_styles.py` converts MML's 2018 SLD files and adds what has changed in the raster since (trams,
harbour areas, closed and unfinished roads, boulder and quarry patterns, fence dots, label halo, cemetery
cross; at 1:50 000 also line widths, some colours, railways, pylons, stones and slope ticks).

## Licence

[CC BY 4.0](LICENSE), except the fonts.

- Styles and symbols are derived from "Maastokartta- ja taustakarttasarjan SLD-esitystyylit",
  Maanmittauslaitos, CC BY 4.0, <https://github.com/nlsfi/geoserver-configurations>. They have been converted
  to QGIS and modified. The preview images include Maanmittauslaitos' Maastokartta raster, CC BY 4.0.
- Credit Maanmittauslaitos when you publish maps made with these styles, for the data too.
- Fonts (`fonts/`) are derived from Liberation Sans and stay under the SIL Open Font License 1.1
  (`fonts/LICENSE-OFL.txt`).
