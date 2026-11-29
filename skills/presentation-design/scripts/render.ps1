param([Parameter(Mandatory=$true)][string]$Deck,[Parameter(Mandatory=$true)][string]$Output)
$ErrorActionPreference='Stop'
$file=(Resolve-Path -LiteralPath $Deck).Path
if ([IO.Path]::GetExtension($file) -ne '.pptx') {throw 'Expected a .pptx file'}
$dest=[IO.Path]::GetFullPath($Output)
if ((Test-Path -LiteralPath $dest) -and (Get-ChildItem -LiteralPath $dest -Force)) {throw 'Use an empty preview directory'}
[IO.Directory]::CreateDirectory($dest) | Out-Null
$app=New-Object -ComObject PowerPoint.Application
$doc=$null
try {
    $doc=$app.Presentations.Open($file,-1,0,0)
    $width=$doc.PageSetup.SlideWidth
    $height=$doc.PageSetup.SlideHeight
    foreach ($slide in $doc.Slides) {
        $slide.Export((Join-Path $dest ('page-{0:D2}.png' -f $slide.SlideIndex)),'PNG',1440,[int](1440*$height/$width))
        foreach ($shape in $slide.Shapes) {
            if ($shape.Left -lt -1 -or $shape.Top -lt -1 -or ($shape.Left+$shape.Width -gt $width+1) -or ($shape.Top+$shape.Height -gt $height+1)) {
                Write-Warning "Page $($slide.SlideIndex), $($shape.Name): bounding box outside slide"
            }
            if ($shape.HasTextFrame -and $shape.TextFrame.HasText) {
                $txt=$shape.TextFrame.TextRange
                if ($txt.BoundTop+$txt.BoundHeight -gt $shape.Top+$shape.Height+2) {
                    Write-Warning "Page $($slide.SlideIndex), $($shape.Name): inspect bottom of text"
                }
            }
        }
    }
} finally {
    if ($doc) {$doc.Close()}
    [void][Runtime.InteropServices.Marshal]::ReleaseComObject($app)
}
