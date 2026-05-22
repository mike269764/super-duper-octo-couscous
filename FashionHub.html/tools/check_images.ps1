$files = Get-ChildItem -Path . -Filter *.html
$regex = 'src="([^"]+)"'

foreach ($file in $files) {
    $content = Get-Content -Raw -Path $file.FullName
    $matches = [regex]::Matches($content, $regex, 'IgnoreCase')
    foreach ($m in $matches) {
        $url = $m.Groups[1].Value
        try {
            $r = Invoke-WebRequest -Uri $url -Method Head -TimeoutSec 10 -UseBasicParsing
            $ctype = $r.Headers['Content-Type'] -as [string]
            $cl = $r.Headers['Content-Length'] -as [string]
            Write-Output ("{0}: {1} -> {2}, {3}, {4}" -f $file.Name, $url, $r.StatusCode, $ctype, $cl)
        } catch {
            Write-Output ("{0}: {1} -> ERROR: {2}" -f $file.Name, $url, $_.Exception.Message)
        }
    }
}
