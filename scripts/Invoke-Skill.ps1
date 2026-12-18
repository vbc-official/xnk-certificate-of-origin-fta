<#
.SYNOPSIS
PowerShell runner for standalone skill repository xnk-certificate-of-origin-fta.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/xnk-certificate-of-origin-fta'
)

$ErrorActionPreference = 'Stop'
$SkillId = '258'
$SkillSlug = 'xnk-certificate-of-origin-fta'
$RepoUrl = 'https://github.com/vbc-official/xnk-certificate-of-origin-fta.git'

$RequiredInputs = @(
    @{ Field = 'Thị trường xuất/nhập khẩu & Form C/O'; Detail = 'Tên nước đối tác để xác định đúng Form C/O (Form D, E, AK, AJ, VJ, CPTPP, RCEP, EUR.1/REX).' },
    @{ Field = 'Mã HS thành phẩm & Định mức NVL (BOM)'; Detail = 'Mã HS 6-8 số của thành phẩm và danh sách từng nguyên phụ liệu cấu thành (kèm mã HS, xuất xứ, hóa đơn mua vào/tờ khai nhập khẩu).' },
    @{ Field = 'Giá xuất xưởng (EXW) hoặc Giá FOB'; Detail = 'Đơn giá bán thành phẩm để tính tỷ lệ RVC.' },
    @{ Field = 'Quy trình sản xuất thực tế'; Detail = 'Mô tả các công đoạn gia công chế biến tại Việt Nam (để loại trừ gia công giản đơn).' }
)
$Checklist = @(
    'Bảng tính toán tiêu chí xuất xứ (RVC hoặc bảng đối chiếu CTC) đạt chuẩn FTA.',
    'Danh mục hồ sơ xin cấp C/O đầy đủ theo Thông tư 05/2018/TT-BCT.',
    'Checklist kiểm tra 13 ô quan trọng trên C/O nhập khẩu trước khi nộp hải quan.',
    'Hướng dẫn xử lý tình huống hàng quá cảnh nước thứ 3 hoặc hóa đơn bên thứ 3.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Lập hồ sơ xin Giấy chứng nhận xuất xứ C/O ưu đãi thuế FTA (Form D, E, EUR.1)'
            Category = 'Xuất Nhập Khẩu, Hải quan & Logistics'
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
