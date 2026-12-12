param([Parameter(Mandatory=$true)][string]$Mapping, [Parameter(Mandatory=$true)][string]$Destination)
$ErrorActionPreference = 'Stop'
$tools = Get-Content -LiteralPath $Mapping -Raw -Encoding UTF8 | ConvertFrom-Json
$links = [ordered]@{
    'Krita'='krita'; 'Inkscape'='inkscape'; 'Audacity'='audacity'; 'LosslessCut'='losslesscut'
    'Subtitle Edit'='subtitleedit'; 'PeaZip'='peazip'; 'LocalSend'='localsend'
    'Qalculate'='qalculate'; 'fre-ac'='freac'; 'Everything'='everything'
    'Visual Studio Code'='vscode'; 'CapFrameX'='capframex'
}
$shell = New-Object -ComObject WScript.Shell
foreach ($name in $links.Keys) {
    $key = $links[$name]
    $exe = $tools.$key
    $path = Join-Path $Destination ($name + '.lnk')
    $link = $shell.CreateShortcut($path)
    $link.TargetPath = $exe
    $link.WorkingDirectory = Split-Path -Parent $exe
    if ($key -eq 'capframex') {
        $link.TargetPath = $tools.dotnet
        $link.Arguments = '"' + (Join-Path $link.WorkingDirectory 'CapFrameX.dll') + '"'
    }
    $link.IconLocation = $exe + ',0'
    $link.Description = "$name - Candlestick Creator Toolkit"
    $link.Save()
    if (-not (Test-Path -LiteralPath ($shell.CreateShortcut($path).TargetPath))) {
        throw "Invalid shortcut for $name"
    }
}
