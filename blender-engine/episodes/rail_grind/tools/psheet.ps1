# run several contact sheets at the same time: psheet.ps1 "name w cols f f f" "name ..."
param([string[]]$Sets)
$w='C:\tantoons\studio'
$jobs=foreach($s in $Sets){Start-Job -ArgumentList $w,$s -ScriptBlock{param($w,$s)
 (Get-Process -Id $PID).PriorityClass='BelowNormal';$env:PYTHONUTF8='1';$env:TEMP="$w\temp";$env:TMP="$w\temp";Set-Location "$w\rail_grind";$p=$s.Split(' ');$r=$p[1..($p.Count-1)]
 & "$w\env\Scripts\python.exe" sheet.py "still/$($p[0]).jpg" @r}}
$null=Wait-Job $jobs -Timeout 100
foreach($j in $jobs){Receive-Job $j -ErrorAction SilentlyContinue 2>&1|ForEach-Object{"$_"}|Select-Object -Last 14; if($j.State -eq 'Running'){'STILL RUNNING, stopped';Stop-Job $j};Remove-Job $j -Force}
