<!DOCTYPE qgis PUBLIC 'http://mrcc.com/qgis.dtd' 'SYSTEM'>
<qgis maxScale="0" simplifyDrawingHints="1" version="3.44.16-Solothurn" labelsEnabled="0" hasScaleBasedVisibilityFlag="1" minScale="150000" simplifyAlgorithm="0" autoRefreshMode="Disabled" simplifyLocal="1" autoRefreshTime="0" simplifyDrawingTol="1" symbologyReferenceScale="-1" simplifyMaxScale="1" styleCategories="Symbology|Labeling|Rendering">
  <renderer-v2 referencescale="-1" forceraster="0" symbollevels="1" enableorderby="0" type="RuleRenderer">
    <rules key="{e994d025-f006-41a2-a068-b102a569c7cd}">
      <rule symbol="0" key="{358def76-d37c-4568-a5d0-f2a46c319f8c}" filter="&quot;kohdeluokka&quot; = 45500" label="45500 Tuulivoimala"/>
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
        <layer enabled="1" class="SvgMarker" pass="1" id="{2ae7d2d7-4681-4575-9055-70e4e620bf0c}" locked="0">
          <Option type="Map">
            <Option value="0" type="QString" name="angle"/>
            <Option value="35,35,35,255,rgb:0.1372549,0.1372549,0.1372549,1" type="QString" name="color"/>
            <Option value="0" type="QString" name="fixedAspectRatio"/>
            <Option value="1" type="QString" name="horizontal_anchor_point"/>
            <Option value="base64:PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZlcnNpb249IjEuMSIgd2lkdGg9IjM0NCIgaGVpZ2h0PSI3NzMiIGlkPSJzdmcyIj48ZGVmcyBpZD0iZGVmczYiLz48ZyB0cmFuc2Zvcm09Im1hdHJpeCgxLjI1LDAsMCwtMS4yNSw4MS44NzUsNzE2LjEyNSkiIGlkPSJnMTAiPjxnIHRyYW5zZm9ybT0ic2NhbGUoMC4xLDAuMSkiIGlkPSJnMTIiPjxwYXRoIGQ9Im0gNzIwLDE3MjAgMCwwIEMgMTY3LjcxOSwxNzIwIC0yODAsMTI3Mi4yOCAtMjgwLDcyMCAtMjgwLDE2Ny43MTkgMTY3LjcxOSwtMjgwIDcyMCwtMjgwIGMgNTUyLjI4LDAgMTAwMCw0NDcuNzE5IDEwMDAsMTAwMCAwLDU1Mi4yOCAtNDQ3LjcyLDEwMDAgLTEwMDAsMTAwMCBsIDAsNDAwMCBNIC00ODAsMzYyMCA3MjAsNDMyMCAxOTIwLDM2MjAiIGlkPSJwYXRoMTQiIHN0eWxlPSJmaWxsOm5vbmU7c3Ryb2tlOiMwMDAwMDA7c3Ryb2tlLXdpZHRoOjM1MDtzdHJva2UtbGluZWNhcDpidXR0O3N0cm9rZS1saW5lam9pbjptaXRlcjtzdHJva2UtbWl0ZXJsaW1pdDoxMDtzdHJva2Utb3BhY2l0eToxO3N0cm9rZS1kYXNoYXJyYXk6bm9uZSIvPjwvZz48L2c+PC9zdmc+" type="QString" name="name"/>
            <Option value="0,-40" type="QString" name="offset"/>
            <Option value="3x:0,0,0,0,0,0" type="QString" name="offset_map_unit_scale"/>
            <Option value="MapUnit" type="QString" name="offset_unit"/>
            <Option value="35,35,35,255,rgb:0.1372549,0.1372549,0.1372549,1" type="QString" name="outline_color"/>
            <Option value="0.2" type="QString" name="outline_width"/>
            <Option value="3x:0,0,0,0,0,0" type="QString" name="outline_width_map_unit_scale"/>
            <Option value="MM" type="QString" name="outline_width_unit"/>
            <Option name="parameters"/>
            <Option value="diameter" type="QString" name="scale_method"/>
            <Option value="55.1824" type="QString" name="size"/>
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
                  <Option value="to_string(0.0*cos(radians(coalesce(degrees((&quot;suunta&quot; / -10000)), 0))) + -40.0*sin(radians(coalesce(degrees((&quot;suunta&quot; / -10000)), 0)))) || ',' || to_string(-40.0*cos(radians(coalesce(degrees((&quot;suunta&quot; / -10000)), 0))) - 0.0*sin(radians(coalesce(degrees((&quot;suunta&quot; / -10000)), 0))))" type="QString" name="expression"/>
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
