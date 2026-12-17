$ErrorActionPreference = 'Stop'
$proposalDir = [System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..\Proposal'))
$docxTarget = Join-Path $proposalDir 'Proposal Skripsi v2 - sitasi Mendeley.docx'
$pdfTarget = [System.IO.Path]::ChangeExtension($docxTarget, '.pdf')
$existingWord = $null
try { $existingWord = [System.Runtime.InteropServices.Marshal]::GetActiveObject('Word.Application') } catch {}
if ($null -ne $existingWord) {
    foreach ($openDocument in $existingWord.Documents) {
        if ($openDocument.FullName -eq $docxTarget) { throw 'Target sedang terbuka; gunakan sesi aktif untuk menjaga perubahan pengguna.' }
    }
}
$exportWord = $null
$exportDocument = $null
try {
    $exportWord = New-Object -ComObject Word.Application
    $exportWord.Visible = $false
    $exportWord.DisplayAlerts = 0
    $exportWord.AutomationSecurity = 3
    $exportDocument = $exportWord.Documents.Open($docxTarget, $false, $false, $false)
    if ($exportDocument.ReadOnly) { throw 'Dokumen terbuka hanya-baca; ekspor dibatalkan.' }
    $exportDocument.Repaginate()
    [void]$exportDocument.Fields.Update()
    foreach ($contents in $exportDocument.TablesOfContents) { [void]$contents.Update() }
    foreach ($figures in $exportDocument.TablesOfFigures) { [void]$figures.Update() }
    $exportDocument.Repaginate()
    foreach ($contents in $exportDocument.TablesOfContents) { [void]$contents.UpdatePageNumbers() }
    foreach ($figures in $exportDocument.TablesOfFigures) { [void]$figures.UpdatePageNumbers() }
    $exportDocument.Save()
    $exportDocument.ExportAsFixedFormat($pdfTarget, 17)
    Write-Output ('Proposal diperbarui; halaman=' + $exportDocument.ComputeStatistics(2))
} finally {
    if ($null -ne $exportDocument) { $exportDocument.Close(0); [void][System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($exportDocument) }
    if ($null -ne $exportWord) { $exportWord.Quit(); [void][System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($exportWord) }
}
