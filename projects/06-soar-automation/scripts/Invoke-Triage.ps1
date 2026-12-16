param([string]$Path = (Join-Path $PSScriptRoot '../data/alerts.json'))
# Offline recommendations, no live actions.
$ErrorActionPreference = 'Stop'
$alerts = @(Get-Content -LiteralPath $Path -Raw | ConvertFrom-Json)
$seen = @{}
$duplicates = 0
$results = @(
  foreach ($a in $alerts) {
    foreach ($field in @('case_id','category','severity','entity')) {
      if ([string]::IsNullOrWhiteSpace([string]$a.$field)) { throw "Missing $field" }
    }
    if ($a.severity -notin @('low','medium','high','critical')) { throw 'Invalid severity' }
    if ($null -eq $a.evidence_count -or $a.evidence_count -lt 0) { throw 'Invalid evidence_count' }
    if ($seen.ContainsKey($a.case_id)) { $duplicates++; continue }
    $seen[$a.case_id] = $true
    if ($a.evidence_count -eq 0) {
      $queue = 'manual-review'; $action = 'Collect and validate evidence'
    } elseif ($a.severity -in @('high','critical')) {
      $queue = 'priority'; $action = 'Escalate and request approved containment review'
    } else {
      $queue = 'standard'; $action = 'Investigate and document findings'
    }
    [pscustomobject]@{case_id=$a.case_id; entity=$a.entity; queue=$queue; recommendation=$action; requires_human_approval=$true}
  }
)
[pscustomobject]@{input_count=$alerts.Count; duplicates=$duplicates; recommendations=$results; actions_executed=0} | ConvertTo-Json -Depth 5
