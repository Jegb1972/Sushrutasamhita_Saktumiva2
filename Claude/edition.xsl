<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform" xmlns:exsl="http://exslt.org/common" xmlns:x="http://www.tei-c.org/ns/1.0" xmlns:tst="https://github.com/tst-project" exclude-result-prefixes="x tst exsl">
<xsl:import href="../lib/xslt/tei-to-html.xsl"/>

<xsl:output method="html" encoding="UTF-8" omit-xml-declaration="yes"/>

<xsl:variable name="root">../lib/</xsl:variable>
<xsl:variable name="injectedscript">../saktumiva/editmode/editmode.mjs</xsl:variable>
<xsl:variable name="injectedroot">../saktumiva/</xsl:variable>

<!-- The page is built in two passes: the shared tei-to-html.xsl builds
     it, then the second pass copies it and adds the edition's own CSS
     at the end of <head>, after the shared stylesheets, so that it wins. -->
<xsl:template match="x:TEI">
    <xsl:variable name="page">
        <xsl:call-template name="TEI"/>
    </xsl:variable>
    <xsl:apply-templates select="exsl:node-set($page)/node()" mode="edition-css"/>
</xsl:template>

<xsl:template match="@*|node()" mode="edition-css">
    <xsl:copy>
        <xsl:apply-templates select="@*|node()" mode="edition-css"/>
    </xsl:copy>
</xsl:template>

<xsl:template match="head" mode="edition-css">
    <xsl:copy>
        <xsl:apply-templates select="@*|node()" mode="edition-css"/>
        <!-- The shared lib/css/transcription.css indents the first line
             of each section (div.lg div.l); the edition text is set
             flush-left. -->
        <!-- When verses that are not adjacent are merged, the editor wraps them
             in an outer <lg>; that outer block must take the full width, so that
             the nested verses' apparatus lines up with the others. Its trailer
             keeps the usual width (60% of the 60% text column). -->
        <style>div.lg div.l { text-indent: 0; }
div.text-block:has(> div.wide) { width: 100%; padding-top: 0; position: static; }
div.text-block:has(> div.wide) > .trailer { width: 36%; }</style>
    </xsl:copy>
</xsl:template>

</xsl:stylesheet>
