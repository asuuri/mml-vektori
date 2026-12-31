<!DOCTYPE qgis PUBLIC 'http://mrcc.com/qgis.dtd' 'SYSTEM'>
<qgis maxScale="0" simplifyDrawingHints="1" version="3.44.16-Solothurn" labelsEnabled="0" hasScaleBasedVisibilityFlag="1" minScale="150000" simplifyAlgorithm="0" autoRefreshMode="Disabled" simplifyLocal="1" autoRefreshTime="0" simplifyDrawingTol="1" symbologyReferenceScale="-1" simplifyMaxScale="1" styleCategories="Symbology|Labeling|Rendering">
  <renderer-v2 referencescale="-1" forceraster="0" symbollevels="1" enableorderby="0" type="RuleRenderer">
    <rules key="{2eec4ee0-3e0f-4904-b591-aafb9ac07242}">
      <rule symbol="0" key="{3477869f-898f-4b30-855e-49b695e73476}" filter="&quot;kohdeluokka&quot; = 44900" label="44900 Muistomerkki"/>
    </rules>
    <symbols>
      <symbol clip_to_extent="1" alpha="1" force_rhr="0" type="marker" name="0" is_animated="0" frame_rate="10">
        <data_defined_properties>
          <Option type="Map">
            <Option value="" type="QString" name="name"/>
            <Option name="properties"/>
            <Option value="collection" type="QString" name="type"/>
          </Option>
        </data_defined_properties>
        <layer enabled="1" class="SvgMarker" pass="1" id="{91911ec9-8d82-4556-811b-838a18483ae7}" locked="0">
          <Option type="Map">
            <Option value="0" type="QString" name="angle"/>
            <Option value="35,35,35,255,rgb:0.1372549,0.1372549,0.1372549,1" type="QString" name="color"/>
            <Option value="0" type="QString" name="fixedAspectRatio"/>
            <Option value="1" type="QString" name="horizontal_anchor_point"/>
            <Option value="base64:PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZlcnNpb249IjEuMSIgd2lkdGg9IjI4OCIgaGVpZ2h0PSIzNzAiIGlkPSJzdmcyIj48ZGVmcyBpZD0iZGVmczYiLz48ZyB0cmFuc2Zvcm09Im1hdHJpeCgxLjI1LDAsMCwtMS4yNSw1Mi4yNzYzNzUsNDQzLjE3ODMpIiBpZD0iZzEwIj48ZyB0cmFuc2Zvcm09InNjYWxlKDAuMSwwLjEpIiBpZD0iZzEyIj48cGF0aCBkPSJNIC0yODAsNzIwIDQzMy4yMTEsMjUxMC40MyBDIDI5OS41ODIsMjYwMy45OSAyMjAsMjc1Ni44NyAyMjAsMjkyMCBjIDAsMjc2LjE0IDIyMy44NTksNTAwIDUwMCw1MDAgMjc2LjE0MSwwIDUwMCwtMjIzLjg2IDUwMCwtNTAwIDAsLTE2My4xMyAtNzkuNTgsLTMxNi4wMSAtMjEzLjIxLC00MDkuNTcgbCA3MDAsLTE4MDAuMDA0IC0yMDAwLjAwMSwwIiBpZD0icGF0aDE0IiBzdHlsZT0iZmlsbDpub25lO3N0cm9rZTojMDAwMDAwO3N0cm9rZS13aWR0aDoyNTA7c3Ryb2tlLWxpbmVjYXA6cm91bmQ7c3Ryb2tlLWxpbmVqb2luOm1pdGVyO3N0cm9rZS1taXRlcmxpbWl0OjEwO3N0cm9rZS1vcGFjaXR5OjE7c3Ryb2tlLWRhc2hhcnJheTpub25lIi8+PC9nPjwvZz48L3N2Zz4=" type="QString" name="name"/>
            <Option value="0,-28" type="QString" name="offset"/>
            <Option value="3x:0,0,0,0,0,0" type="QString" name="offset_map_unit_scale"/>
            <Option value="MapUnit" type="QString" name="offset_unit"/>
            <Option value="35,35,35,255,rgb:0.1372549,0.1372549,0.1372549,1" type="QString" name="outline_color"/>
            <Option value="0.2" type="QString" name="outline_width"/>
            <Option value="3x:0,0,0,0,0,0" type="QString" name="outline_width_map_unit_scale"/>
            <Option value="MM" type="QString" name="outline_width_unit"/>
            <Option name="parameters"/>
            <Option value="diameter" type="QString" name="scale_method"/>
            <Option value="46.7027" type="QString" name="size"/>
            <Option value="3x:0,0,0,0,0,0" type="QString" name="size_map_unit_scale"/>
            <Option value="MapUnit" type="QString" name="size_unit"/>
            <Option value="1" type="QString" name="vertical_anchor_point"/>
          </Option>
          <data_defined_properties>
            <Option type="Map">
              <Option value="" type="QString" name="name"/>
              <Option type="Map" name="properties">
                <Option type="Map" name="angle">
                  <Option value="true" type="bool" name="active"/>
                  <Option value="coalesce(degrees((&quot;suunta&quot; / -10000)), 0)" type="QString" name="expression"/>
                  <Option value="3" type="int" name="type"/>
                </Option>
                <Option type="Map" name="offset">
                  <Option value="true" type="bool" name="active"/>
                  <Option value="to_string(0.0*cos(radians(coalesce(degrees((&quot;suunta&quot; / -10000)), 0))) + -28.0*sin(radians(coalesce(degrees((&quot;suunta&quot; / -10000)), 0)))) || ',' || to_string(-28.0*cos(radians(coalesce(degrees((&quot;suunta&quot; / -10000)), 0))) - 0.0*sin(radians(coalesce(degrees((&quot;suunta&quot; / -10000)), 0))))" type="QString" name="expression"/>
                  <Option value="3" type="int" name="type"/>
                </Option>
              </Option>
              <Option value="collection" type="QString" name="type"/>
            </Option>
          </data_defined_properties>
        </layer>
      </symbol>
    </symbols>
    <data-defined-properties>
      <Option type="Map">
        <Option value="" type="QString" name="name"/>
        <Option name="properties"/>
        <Option value="collection" type="QString" name="type"/>
      </Option>
    </data-defined-properties>
  </renderer-v2>
  <selection mode="Default">
    <selectionColor invalid="1"/>
  </selection>
  <blendMode>0</blendMode>
  <featureBlendMode>0</featureBlendMode>
  <layerOpacity>1</layerOpacity>
  <layerGeometryType>0</layerGeometryType>
</qgis>
