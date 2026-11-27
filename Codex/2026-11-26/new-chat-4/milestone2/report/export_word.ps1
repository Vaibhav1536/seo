$ErrorActionPreference = 'Stop'
$taskRoot = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
$packageRoot = Join-Path $taskRoot 'CSET489_M2_SEO-012'
$wordExport = $null
$documentExport = $null
try {
    # Dedicated document-format conversion instance. No UI or browser automation.
    $wordExport = New-Object -ComObject Word.Application
    $wordExport.Visible = $false
    $wordExport.DisplayAlerts = 0
    foreach ($item in @(
        @{ Source = (Join-Path $packageRoot 'sources\Official_Milestone_II_Template.docx'); Destination = (Join-Path $packageRoot 'qa\Template_Reference.pdf') },
        @{ Source = (Join-Path $packageRoot 'report\CSET489_M2_SEO-012.docx'); Destination = (Join-Path $packageRoot 'report\CSET489_M2_SEO-012.pdf') }
    )) {
        $documentExport = $wordExport.Documents.Open($item.Source, $false, $true, $false)
        $documentExport.ExportAsFixedFormat($item.Destination, 17, $false)
        $documentExport.Close(0)
        [void][Runtime.InteropServices.Marshal]::ReleaseComObject($documentExport)
        $documentExport = $null
        Write-Output $item.Destination
    }
} finally {
    if ($null -ne $documentExport) { $documentExport.Close(0) }
    if ($null -ne $wordExport) {
        $wordExport.Quit(0)
        [void][Runtime.InteropServices.Marshal]::ReleaseComObject($wordExport)
    }
}
