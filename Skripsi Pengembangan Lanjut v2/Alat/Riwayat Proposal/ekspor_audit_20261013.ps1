$ErrorActionPreference = 'Stop'
$proposalRoot = [System.IO.Path]::GetFullPath($PSScriptRoot)
$auditBackup = Join-Path (Split-Path $proposalRoot -Parent) 'Analisis\Audit Sitasi 20261013\Revisi\Sebelum revisi'
$stems = @('Proposal Skripsi v2 - sitasi Mendeley', 'Proposal Skripsi v2 - sitasi Mendeley - pedoman Filkom')
$wordAudit = $null
try {
    $wordAudit = New-Object -ComObject Word.Application
    $wordAudit.Visible = $false
    $wordAudit.DisplayAlerts = 0
    $wordAudit.AutomationSecurity = 3
    foreach ($stem in $stems) {
        $docxPath = [System.IO.Path]::GetFullPath((Join-Path $proposalRoot ($stem + '.docx')))
        $pdfPath = [System.IO.Path]::GetFullPath((Join-Path $proposalRoot ($stem + '.pdf')))
        if (-not $docxPath.StartsWith($proposalRoot + '\') -or -not $pdfPath.StartsWith($proposalRoot + '\')) {
            throw 'Target export outside proposal folder.'
        }
        $pdfBackup = Join-Path $auditBackup ($stem + '.pdf')
        if (-not (Test-Path -LiteralPath $pdfBackup)) { Copy-Item -LiteralPath $pdfPath -Destination $pdfBackup }
        $documentAudit = $null
        try {
            $documentAudit = $wordAudit.Documents.Open($docxPath, $false, $false, $false)
            $documentAudit.Repaginate()
            [void]$documentAudit.Fields.Update()
            foreach ($tocAudit in $documentAudit.TablesOfContents) { [void]$tocAudit.Update() }
            foreach ($tofAudit in $documentAudit.TablesOfFigures) { [void]$tofAudit.Update() }
            $documentAudit.Repaginate()
            foreach ($tocAudit in $documentAudit.TablesOfContents) { [void]$tocAudit.UpdatePageNumbers() }
            foreach ($tofAudit in $documentAudit.TablesOfFigures) { [void]$tofAudit.UpdatePageNumbers() }
            $documentAudit.Save()
            $documentAudit.ExportAsFixedFormat($pdfPath, 17)
            Write-Output ($stem + ': exported; pages=' + $documentAudit.ComputeStatistics(2))
        } finally {
            if ($null -ne $documentAudit) {
                $documentAudit.Close(0)
                [void][System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($documentAudit)
            }
        }
    }
} finally {
    if ($null -ne $wordAudit) {
        $wordAudit.Quit()
        [void][System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($wordAudit)
    }
}
