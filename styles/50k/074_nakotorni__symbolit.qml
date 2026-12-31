<!DOCTYPE qgis PUBLIC 'http://mrcc.com/qgis.dtd' 'SYSTEM'>
<qgis maxScale="0" simplifyDrawingHints="1" version="3.44.16-Solothurn" labelsEnabled="0" hasScaleBasedVisibilityFlag="1" minScale="150000" simplifyAlgorithm="0" autoRefreshMode="Disabled" simplifyLocal="1" autoRefreshTime="0" simplifyDrawingTol="1" symbologyReferenceScale="-1" simplifyMaxScale="1" styleCategories="Symbology|Labeling|Rendering">
  <renderer-v2 referencescale="-1" forceraster="0" symbollevels="1" enableorderby="0" type="RuleRenderer">
    <rules key="{575354cd-95d9-4456-a937-440235a42d86}">
      <rule symbol="0" key="{59d144c4-0d09-4a46-b934-77631d52dd4a}" filter="&quot;kohdeluokka&quot; = 45000" label="45000 NÃ¤kÃ¶torni"/>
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
        <layer enabled="1" class="SvgMarker" pass="1" id="{8df913b4-82d2-4ef8-be05-c949dea53b08}" locked="0">
          <Option type="Map">
            <Option value="0" type="QString" name="angle"/>
            <Option value="35,35,35,255,rgb:0.1372549,0.1372549,0.1372549,1" type="QString" name="color"/>
            <Option value="0" type="QString" name="fixedAspectRatio"/>
            <Option value="1" type="QString" name="horizontal_anchor_point"/>
            <Option value="base64:PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZlcnNpb249IjEuMSIgd2lkdGg9IjI4MSIgaGVpZ2h0PSI1MTYiIGlkPSJzdmcyIj48ZGVmcyBpZD0iZGVmczYiLz48cGF0aCBkPSJtIDE0MC42MjUsMjYxLjA2MzU2IDAsLTEwLjY4ODU2IGMgLTY5LjAzNTEyNSwwIC0xMjUsNTUuOTY1IC0xMjUsMTI1IDAsNjkuMDM1MTIgNTUuOTY0ODc1LDEyNSAxMjUsMTI1IDY5LjAzNSwwIDEyNSwtNTUuOTY0ODggMTI1LC0xMjUgMCwtNjkuMDM1IC01NS45NjUsLTEyNSAtMTI1LC0xMjUgbCAwLC0yNTAiIGlkPSJwYXRoMTQiIHN0eWxlPSJmaWxsOm5vbmU7c3Ryb2tlOiMwMDAwMDA7c3Ryb2tlLXdpZHRoOjMxLjI1O3N0cm9rZS1saW5lY2FwOmJ1dHQ7c3Ryb2tlLWxpbmVqb2luOm1pdGVyO3N0cm9rZS1taXRlcmxpbWl0OjEwO3N0cm9rZS1vcGFjaXR5OjE7c3Ryb2tlLWRhc2hhcnJheTpub25lIi8+PHBhdGggc3R5bGU9ImZpbGw6I2ZmZmZmZjtmaWxsLXJ1bGU6ZXZlbm9kZDtzdHJva2U6IzAwMDAwMDtzdHJva2Utd2lkdGg6MXB4O3N0cm9rZS1saW5lY2FwOmJ1dHQ7c3Ryb2tlLWxpbmVqb2luOm1pdGVyO3N0cm9rZS1vcGFjaXR5OjE7ZmlsbC1vcGFjaXR5OjEiIGlkPSJwYXRoMjk4MiIgZD0ibSAtMjI5LjY3MTYxLDI5OC4zODg3NiBhIDExNC44MzU4MSwxMTQuODM1ODEgMCAxIDEgLTIyOS42NzE2MSwwIDExNC44MzU4MSwxMTQuODM1ODEgMCAxIDEgMjI5LjY3MTYxLDAgeiIgdHJhbnNmb3JtPSJtYXRyaXgoMC45NjE4NTIyLDAsMCwwLjk2MTg1MjIsNDcyLjczODcsODguMTQ0OTc0KSIvPjwvc3ZnPg==" type="QString" name="name"/>
            <Option value="0,-20" type="QString" name="offset"/>
            <Option value="3x:0,0,0,0,0,0" type="QString" name="offset_map_unit_scale"/>
            <Option value="MapUnit" type="QString" name="offset_unit"/>
            <Option value="35,35,35,255,rgb:0.1372549,0.1372549,0.1372549,1" type="QString" name="outline_color"/>
            <Option value="0.2" type="QString" name="outline_width"/>
            <Option value="3x:0,0,0,0,0,0" type="QString" name="outline_width_map_unit_scale"/>
            <Option value="MM" type="QString" name="outline_width_unit"/>
            <Option name="parameters"/>
            <Option value="diameter" type="QString" name="scale_method"/>
            <Option value="45.7442" type="QString" name="size"/>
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
