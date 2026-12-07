<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform" xmlns:x="http://www.tei-c.org/ns/1.0" exclude-result-prefixes="x">
<!--
  Used by render-html, on top of a folder's edition.xsl, for the
  pre-rendered edition pages: a section's <trailer> (e.g. "[cf. 1938 ed.
  2.9.5]") is printed at the top of its apparatus column instead of under
  the text. Sections without an apparatus column keep the trailer where it
  was. The .xml pages, rendered in the browser, are not affected.
-->

<xsl:key name="standoff" match="x:standOff[@type='apparatus' or @type='notes1' or @type='notes2' or @type='notes3' or @type='notes4']" use="@corresp"/>

<!-- A trailer goes into the apparatus column of its parent section or, if
     that has none, of the section just before it, as in
     <lg><lg xml:id="SS.6.27.6">...</lg><trailer>...</trailer></lg>.
     "Has an apparatus column" is the test that the x:lg and x:p templates
     in lib/xslt/apparatus.xsl use. -->
<xsl:template match="x:text//x:trailer[../self::x:lg[not(parent::*[local-name()='q' or local-name()='quote'])][key('standoff',concat('#',@xml:id)) or descendant::x:app]
                                     or ../self::x:p[key('standoff',concat('#',@xml:id)) or descendant::x:app]
                                     or preceding-sibling::*[1][self::x:lg[not(parent::*[local-name()='q' or local-name()='quote'])] or self::x:p][key('standoff',concat('#',@xml:id)) or descendant::x:app]]"/>

<!-- apparatus-inline starts every apparatus column; the context is the
     section. Same as in lib/xslt/apparatus.xsl, with the trailer(s) first. -->
<xsl:template name="apparatus-inline">
  <xsl:apply-templates select="self::x:lg/x:trailer | self::x:p/x:trailer" mode="apparatus-column"/>
  <xsl:apply-templates select="(self::x:lg | self::x:p)/following-sibling::*[1][self::x:trailer]
                               [not(../self::x:lg[not(parent::*[local-name()='q' or local-name()='quote'])][key('standoff',concat('#',@xml:id)) or descendant::x:app]
                                 or ../self::x:p[key('standoff',concat('#',@xml:id)) or descendant::x:app])]" mode="apparatus-column"/>
  <xsl:for-each select=".//x:app">
    <xsl:call-template name="app">
      <xsl:with-param name="corresp" select="./ancestor::*[@xml:id]/@xml:id"/>
    </xsl:call-template>
  </xsl:for-each>
</xsl:template>

<xsl:template match="x:trailer" mode="apparatus-column">
  <div class="trailer" style="display: block; width: auto; text-align: left; font-size: inherit; line-height: inherit; margin-bottom: 0.4rem;">
    <xsl:call-template name="lang"/>
    <xsl:apply-templates/>
  </div>
</xsl:template>

</xsl:stylesheet>
