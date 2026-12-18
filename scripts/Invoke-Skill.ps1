<#
.SYNOPSIS
PowerShell runner for standalone skill repository str-investor-dataroom-due-diligence.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/str-investor-dataroom-due-diligence'
)

$ErrorActionPreference = 'Stop'
$SkillId = '381'
$SkillSlug = 'str-investor-dataroom-due-diligence'
$RepoUrl = 'https://github.com/vbc-official/str-investor-dataroom-due-diligence.git'

$RequiredInputs = @(
    @{ Field = 'Corporate & Cap Table Docs'; Detail = 'Incorporation charter, bylaws, board consents, cap table export, and issued SAFEs/notes.' },
    @{ Field = 'Financial & Tax Package'; Detail = 'Monthly P&L/balance sheet, 3-year model, bank statements, and prior tax filings.' },
    @{ Field = 'Commercial & Customer Proof'; Detail = 'Top customer contracts, cohort retention workbook, pipeline report, and churn log.' },
    @{ Field = 'IP & Employment Records'; Detail = 'Signed PIIAs/IP assignments for all founders and contractors, plus key vendor agreements.' }
)
$Checklist = @(
    '7-folder numbered due diligence data room structure',
    'Master Diligence Readiness Tracker with Tier 1 / Tier 2 access tags',
    'IP, 83(b), and cap table hygiene audit log',
    'Data Room ''Read Me First'' index and metric reconciliation note'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Organizing an Investor-Ready Data Room for Due Diligence'
            Category = 'Startup, SaaS & Business Finance'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
