<!DOCTYPE qgis PUBLIC 'http://mrcc.com/qgis.dtd' 'SYSTEM'>
<qgis maxScale="0" simplifyDrawingHints="1" version="3.44.16-Solothurn" labelsEnabled="0" hasScaleBasedVisibilityFlag="1" minScale="150000" simplifyAlgorithm="0" autoRefreshMode="Disabled" simplifyLocal="1" autoRefreshTime="0" simplifyDrawingTol="1" symbologyReferenceScale="-1" simplifyMaxScale="1" styleCategories="Symbology|Labeling|Rendering">
  <renderer-v2 referencescale="-1" forceraster="0" symbollevels="1" enableorderby="0" type="RuleRenderer">
    <rules key="{88d09725-2ecd-46d0-909e-e6d1316c934d}">
      <rule symbol="0" key="{2ee4cc0a-4348-40da-954c-c5cb0020aa43}" filter="&quot;kohdeluokka&quot; = 44800" label="44800 Masto"/>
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
        <layer enabled="1" class="SvgMarker" pass="1" id="{3b1e7534-746f-4b31-8dd8-5d606cb70169}" locked="0">
          <Option type="Map">
            <Option value="0" type="QString" name="angle"/>
            <Option value="35,35,35,255,rgb:0.1372549,0.1372549,0.1372549,1" type="QString" name="color"/>
            <Option value="0" type="QString" name="fixedAspectRatio"/>
            <Option value="1" type="QString" name="horizontal_anchor_point"/>
            <Option value="base64:PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZlcnNpb249IjEuMSIgd2lkdGg9IjQwNiIgaGVpZ2h0PSI2MDYiIGlkPSJzdmcyIj48ZGVmcyBpZD0iZGVmczYiLz48ZyB0cmFuc2Zvcm09Im1hdHJpeCgxLjI1LDAsMCwtMS4yNSwxMTMuMTI1LDQ5Mi44NzUpIiBpZD0iZzEwIj48ZyB0cmFuc2Zvcm09InNjYWxlKDAuMSwwLjEpIiBpZD0iZzEyIj48cGF0aCBkPSJtIC03ODAsNzIwIDMwMDAsMCBNIDcyMCwtNzgwIDcyMCwzNzIwIE0gMjAsMjcyMCA3MjAsMzcyMCAxNDIwLDI3MjAiIGlkPSJwYXRoMTQiIHN0eWxlPSJmaWxsOm5vbmU7c3Ryb2tlOiMwMDAwMDA7c3Ryb2tlLXdpZHRoOjI1MDtzdHJva2UtbGluZWNhcDpyb3VuZDtzdHJva2UtbGluZWpvaW46bWl0ZXI7c3Ryb2tlLW1pdGVybGltaXQ6MTA7c3Ryb2tlLW9wYWNpdHk6MTtzdHJva2UtZGFzaGFycmF5Om5vbmUiLz48cGF0aCBkPSJtIDEzMjAsNzIwIGMgMCwzMzEuMzcgLTI2OC42Myw2MDAgLTYwMCw2MDAgLTMzMS4zNjcsMCAtNjAwLC0yNjguNjMgLTYwMCwtNjAwIDAsLTMzMS4zNjcgMjY4LjYzMywtNjAwIDYwMCwtNjAwIDMzMS4zNywwIDYwMCwyNjguNjMzIDYwMCw2MDAiIGlkPSJwYXRoMTYiIHN0eWxlPSJmaWxsOiMwMDAwMDA7ZmlsbC1vcGFjaXR5OjE7ZmlsbC1ydWxlOm5vbnplcm87c3Ryb2tlOm5vbmUiLz48L2c+PC9nPjwvc3ZnPg==" type="QString" name="name"/>
            <Option value="0,-20" type="QString" name="offset"/>
            <Option value="3x:0,0,0,0,0,0" type="QString" name="offset_map_unit_scale"/>
            <Option value="MapUnit" type="QString" name="offset_unit"/>
            <Option value="35,35,35,255,rgb:0.1372549,0.1372549,0.1372549,1" type="QString" name="outline_color"/>
            <Option value="0.2" type="QString" name="outline_width"/>
            <Option value="3x:0,0,0,0,0,0" type="QString" name="outline_width_map_unit_scale"/>
            <Option value="MM" type="QString" name="outline_width_unit"/>
            <Option name="parameters"/>
            <Option value="diameter" type="QString" name="scale_method"/>
            <Option value="77.0462" type="QString" name="size"/>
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
                  <Option value="to_string(0.0*cos(radians(coalesce(degrees((&quot;suunta&quot; / -10000)), 0))) + -20.0*sin(radians(coalesce(degrees((&quot;suunta&quot; / -10000)), 0)))) || ',' || to_string(-20.0*cos(radians(coalesce(degrees((&quot;suunta&quot; / -10000)), 0))) - 0.0*sin(radians(coalesce(degrees((&quot;suunta&quot; / -10000)), 0))))" type="QString" name="expression"/>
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
