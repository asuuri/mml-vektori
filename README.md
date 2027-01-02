# Maastokartta 1:10 000, 1:50 000 and 1:100 000 styles for QGIS

Makes the National Land Survey of Finland's open vector data look like the raster Maastokartta at
1:10 000, 1:50 000 and 1:100 000. See `preview.png`, `preview-50k.png` and `preview-100k.png`: raster on the
left, these styles on the right.

## Use

1. Download the data.
   - 1:10 000 and 1:50 000: Maastotietokanta as **GeoPackage** (whole country, municipality or free area):
     <https://asiointi.maanmittauslaitos.fi/karttapaikka/tiedostopalvelu/maastotietokanta>
   - 1:100 000: a separate product, Maastokartta (vector) 1:100 000, from the same file service. It comes as
     Shapefiles, one zip per map sheet (such as `L41.zip`, 96 x 48 km). No need to unpack them.
2. Install the two fonts in `fonts/` (backslanted lettering for water names), then restart QGIS.
   Without them, water names are drawn in an ordinary font.
3. Create a project. Give all the data files, in any order:

       python3 make_project.py --scale 10k,50k,100k maastokartta.qgz DATA.gpkg L41.zip K42.zip

   | `--scale` | map | visible |
   |---|---|---|
   | `10k` (default) | 1:10 000 | 1:30 000 and closer |
   | `50k` | 1:50 000 | 1:150 000 and closer |
   | `100k` | 1:100 000 | 1:300 000 and closer |
   | `10k,50k,100k` | several in one project | changes at 1:30 000 and 1:80 000 |

   Any combination works; `both` means `10k,50k`. The 1:100 000 sheets are joined into one GeoPackage next to
   the project (`maastokartta_100k.gpkg`), which the project needs. It is overwritten when you run the script again.

4. Open `maastokartta.qgz` in QGIS. It opens in Lahti, or in the middle of the data if the data does not reach
   there. To open somewhere else, add `--center E,N` in ETRS-TM35FIN metres, such as `--center 385000,6672000`.
   The map is blank when zoomed out further than the table says.

### Dark map for a drone ground station

Add `--theme dark` to get a dim version of any of the maps:

    python3 make_project.py --scale 10k,50k,100k --theme dark dark.qgz DATA.gpkg L41.zip

1:10 000, normal and dark (Lahti):

![1:10 000 map, normal and dark](preview-dark-10k.png)

1:50 000 and 1:100 000, dark:

![Dark 1:50 000 and 1:100 000 maps](preview-dark.png)

- **Amber:** masts, power lines, chimneys, wind turbines, towers and cableways. Runways are a darker amber.
  Power lines and cableways are drawn 1.6 times wider than on the normal map.
- **Red:** shooting areas, protection zones and the border zone. Nature reserves are green.
- Everything else is dim. Bright magenta, cyan, green and white are not used, so they are free for the
  flight path, aircraft and geofence.

This is a background map, not a flight safety source. Obstacles are only those in MML's data, and it has no
airspace or UAS zones. A place name can cover an obstacle symbol. The 1:100 000 map
leaves out chimneys, pylons and obstacle heights, so use the closer maps for flying.

Use the project rather than loading styles by hand: the map depends on the drawing order, and some
tables (roads, railways, boundaries) are drawn several times. Single styles are in `styles/10k/`,
`styles/50k/` and `styles/100k/`, numbered from the bottom of the map to the top; symbols are embedded in the files.

## Differences from the raster

- Phase of dashes and fill patterns differs. Printed-sheet coordinate crosses are left out.
- The whole-country GeoPackage has only one placement for each place name, so at 1:50 000 some names overlap,
  mostly Finnish and Swedish pairs.
- Label size and spacing were calibrated by measurement and are within a few metres.
- The raster can show older data than the vector files. Many sea marks, for example, are on the raster but
  not in the vector data.
- Not compared against the raster, because the test areas had none:
  - 1:10 000 and 1:50 000: most sea marks and buoys, shooting areas, pipelines, light rail (drawn like trams), some rarer point symbols
  - 1:10 000 only: national border
  - 1:50 000 only: depth contours beyond 10 m, wind turbines, water towers, tunnel mouths
  - 1:100 000 only: gas pipelines, tree line, water towers

  Apart from light rail, these follow MML's own style definitions.
- At 1:100 000, rapids, gates, substations, chimneys and junction points are in the data but not on the raster,
  so they are not drawn. The few names set along a curve are drawn straight.
- The source repository also has 1:250 000 and 1:500 000, which are not covered here. They use other data products.

## Rebuilding

    git clone https://github.com/nlsfi/geoserver-configurations
    python3 tools/build_styles.py geoserver-configurations styles
    python3 tools/build_dark.py styles

`build_styles.py` converts MML's 2018 SLD files and adds what has changed in the raster since (trams,
harbour areas, closed and unfinished roads, boulder and quarry patterns, fence dots, label halo, cemetery
cross; at 1:50 000 also line widths, some colours, railways, pylons, stones and slope ticks; at 1:100 000 line widths, hatching,
fill patterns, borders, metro tunnels, and built-up areas drawn over rock).

## Licence

[CC BY 4.0](LICENSE), except the fonts.

- Styles and symbols are derived from "Maastokartta- ja taustakarttasarjan SLD-esitystyylit",
  Maanmittauslaitos, CC BY 4.0, <https://github.com/nlsfi/geoserver-configurations>. They have been converted
  to QGIS and modified. The preview images include Maanmittauslaitos' Maastokartta raster, CC BY 4.0.
- Credit Maanmittauslaitos when you publish maps made with these styles, for the data too.
- Fonts (`fonts/`) are derived from Liberation Sans and stay under the SIL Open Font License 1.1
  (`fonts/LICENSE-OFL.txt`).
