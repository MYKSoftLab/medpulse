# Saatte deneme icin kadrani hazirlar (Play dosyasi degildir): medpulse.apk
# Bilgisayara ozel yollar depoya girmeyen yerel.ps1 icinde verilir: $sdk, $a (anahtar dosyasi), $parola, $env:JAVA_HOME
$ErrorActionPreference = 'Stop'
if (-not (Test-Path "$PSScriptRoot\yerel.ps1")) { throw 'yerel.ps1 yok (README.md dosyasina bak)' }
. "$PSScriptRoot\yerel.ps1"
$bt = "$sdk\build-tools\36.0.0"
if (-not (Test-Path $a)) { throw 'anahtar dosyasi yok' }
$o = Join-Path ([IO.Path]::GetTempPath()) "kadran-derle-$PID-$(Get-Random)"; New-Item -ItemType Directory $o | Out-Null
function Dene($ad) { if ($LASTEXITCODE) { throw "$ad basarisiz" } }
& "$bt\aapt2.exe" compile --dir "$PSScriptRoot\res" -o "$o\res.zip"; Dene aapt2
& "$bt\aapt2.exe" link -I "$sdk\platforms\android-36\android.jar" --manifest "$PSScriptRoot\AndroidManifest.xml" -o "$o\1.apk" "$o\res.zip"; Dene link
& "$bt\zipalign.exe" -f 4 "$o\1.apk" "$o\2.apk"; Dene zipalign
& "$bt\apksigner.bat" sign --v4-signing-enabled false --ks $a --ks-pass "pass:$parola" --out "$PSScriptRoot\medpulse.apk" "$o\2.apk"; Dene apksigner
Remove-Item -Recurse $o
"HAZIR: $((Get-Item "$PSScriptRoot\medpulse.apk").Length) bayt"
