<#
.SYNOPSIS
PowerShell runner for standalone skill repository ctr-consulting-retainer-agreement.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ctr-consulting-retainer-agreement'
)

$ErrorActionPreference = 'Stop'
$SkillId = '113'
$SkillSlug = 'ctr-consulting-retainer-agreement'
$RepoUrl = 'https://github.com/vbc-official/ctr-consulting-retainer-agreement.git'

$RequiredInputs = @(
    @{ Field = 'Bên Thuê tư vấn & Bên Tư vấn'; Detail = 'Thông tin pháp nhân (hoặc cá nhân chuyên gia), lĩnh vực tư vấn, đội ngũ chuyên gia chính (Key Personnel).' },
    @{ Field = 'Mục tiêu & Phạm vi SOW'; Detail = 'Các hạng mục khảo sát, hội thảo, báo cáo chẩn đoán, tài liệu quy trình cần bàn giao.' },
    @{ Field = 'Cơ chế Phí tư vấn'; Detail = 'Phí cố định trọn gói (Fixed Fee), phí theo giờ/ngày công (Time & Materials) hoặc phí định kỳ (Retainer) + chi phí công tác.' },
    @{ Field = 'Trách nhiệm phối hợp của Khách hàng'; Detail = 'Cung cấp số liệu, cử nhân sự đầu mối, thời hạn phản hồi tài liệu.' },
    @{ Field = 'Bảo mật & Không lôi kéo nhân sự'; Detail = 'Thời hạn bảo mật thông tin doanh nghiệp, điều khoản không tuyển dụng nhân sự của nhau (Non-solicitation).' }
)
$Checklist = @(
    'Hợp đồng dịch vụ tư vấn chuyên môn và mẫu Phụ lục SOW chi tiết.',
    'Danh mục sản phẩm bàn giao (Deliverables) làm căn cứ nghiệm thu rõ ràng.',
    'Điều khoản bảo mật, quyền sở hữu phương pháp luận và giới hạn trách nhiệm.',
    'Điều khoản Non-solicitation và quy chế duyệt chi phí phát sinh.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Soạn thảo Hợp đồng tư vấn chuyên môn và Phạm vi công việc (SOW)'
            Category = 'Hợp đồng B2B & Hành chính Nghị định 30/2020'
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
