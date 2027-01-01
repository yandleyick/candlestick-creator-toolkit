param([Parameter(Mandatory=$true)][string]$Mapping, [Parameter(Mandatory=$true)][string]$Destination)
$ErrorActionPreference = 'Stop'
$tools = Get-Content -LiteralPath $Mapping -Raw -Encoding UTF8 | ConvertFrom-Json
$links = [ordered]@{
    'Krita'='krita'; 'Inkscape'='inkscape'; 'Audacity'='audacity'; 'LosslessCut'='losslesscut'
    'Subtitle Edit'='subtitleedit'; 'PeaZip'='peazip'; 'LocalSend'='localsend'
    'Qalculate'='qalculate'; 'fre-ac'='freac'; 'Everything'='everything'
    'Visual Studio Code'='vscode'; 'CapFrameX'='capframex'
    'ScreenToGif'='screentogif'; 'ImageGlass'='imageglass'
    'MKVToolNix'='mkvtoolnix'; 'VLC'='vlc'
}
$manifest = Get-Content -LiteralPath (Join-Path $PSScriptRoot '..\catalog\fmhy-package-lock.json') -Raw -Encoding UTF8 | ConvertFrom-Json
foreach ($record in $manifest.packages) {
    if ($record.shortcut) {
        $key = $record.shortcut.command
        $label = $record.shortcut.name
        if ($label -ne [System.IO.Path]::GetFileName($label) -or -not $record.commands.PSObject.Properties[$key]) {
            throw "Invalid shortcut for $key"
        }
        $links[$label] = $key
    }
}
$external = [ordered]@{
    'Blender (system)'='blender-system'; 'OBS Studio (system)'='obs-system'
    'DaVinci Resolve'='resolve'; 'Unreal Editor'='ue'; 'Ableton Live'='ableton'
    'Adobe Premiere Pro'='premiere'; 'Adobe After Effects'='ae'; 'Shure MOTIV Mix'='motiv-mix'
    'Mosh-Pro'='mosh-pro'; 'Antigravity'='antigravity'
}
foreach ($label in $external.Keys) {
    $id = $external[$label]
    if ($tools.$id -and (Test-Path -LiteralPath $tools.$id -PathType Leaf)) { $links[$label] = $id }
}
$shell = New-Object -ComObject WScript.Shell
foreach ($name in $links.Keys) {
    $key = $links[$name]
    if (-not $tools.$key) { throw "Missing toolkit command $key" }
    $exe = $tools.$key
    $path = Join-Path $Destination ($name + '.lnk')
    $link = $shell.CreateShortcut($path)
    $link.TargetPath = $exe
    $appDir = Split-Path -Parent $exe
    if ($key -eq 'capframex') {
        $assembly = Join-Path $appDir 'CapFrameX.dll'
        if (-not (Test-Path -LiteralPath $assembly -PathType Leaf)) {
            throw 'Missing CapFrameX assembly'
        }
        $link.TargetPath = $tools.dotnet
        $link.Arguments = '"' + $assembly + '"'
    }
    # Changing TargetPath can reset WorkingDirectory to the runtime folder.
    $link.WorkingDirectory = $appDir
    $link.IconLocation = $exe + ',0'
    $link.Description = "$name - Candlestick Creator Toolkit"
    $link.Save()
    $saved = $shell.CreateShortcut($path)
    if (-not (Test-Path -LiteralPath $saved.TargetPath -PathType Leaf)) {
        throw "Invalid shortcut for $name"
    }
    if ($key -eq 'capframex' -and ($saved.Arguments.Trim('"') -ne $assembly -or
        $saved.WorkingDirectory -ne $appDir -or $saved.TargetPath -ne $tools.dotnet)) {
        throw 'Invalid CapFrameX command'
    }
}
