param(
    [Parameter(Mandatory = $true)][string]$Document,
    [string]$ReviewPdf
)

$ErrorActionPreference = 'Stop'
$source = (Resolve-Path -LiteralPath $Document).Path
$word = New-Object -ComObject Word.Application
$manual = $null
try {
    $word.Visible = $false
    $word.DisplayAlerts = 0
    $word.AutomationSecurity = 3
    $manual = $word.Documents.Open($source)
    $manual.Repaginate()
    if ($manual.TablesOfContents.Count -ne 1) { throw 'Expected one native Word table of contents.' }
    $toc = $manual.TablesOfContents.Item(1)
    $toc.Update()
    $toc.Range.ParagraphFormat.SpaceBefore = 0
    $toc.Range.ParagraphFormat.SpaceAfter = 2
    $toc.Range.ParagraphFormat.LineSpacingRule = 4
    $toc.Range.ParagraphFormat.LineSpacing = 20
    $manual.Repaginate()
    $toc.UpdatePageNumbers()
    $manual.Save()
    if ($ReviewPdf) {
        $pdf = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($ReviewPdf)
        $manual.ExportAsFixedFormat($pdf, 17)
    }
    "Word pages: $($manual.ComputeStatistics(2))"
} finally {
    if ($null -ne $manual) { $manual.Close(0) }
    if ($word.Documents.Count -eq 0) { $word.Quit(0) }
}
