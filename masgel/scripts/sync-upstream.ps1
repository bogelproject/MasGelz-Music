param([Parameter(Mandatory=$true)][ValidatePattern('^v\d+\.\d+\.\d+$')][string]$Tag)
$ErrorActionPreference='Stop'
function Run-Git { & git @args; if ($LASTEXITCODE -ne 0) { throw 'Git failed; inspect status and resolve manually.' } }
if (git status --porcelain) { throw 'Working tree must be clean' }
Run-Git remote get-url upstream
Run-Git fetch upstream "refs/tags/${Tag}:refs/tags/upstream/$Tag"
Run-Git switch -c "sync/$Tag"
Run-Git merge --no-commit --no-ff "refs/tags/upstream/$Tag"
Write-Host 'Review, test and commit manually. No push performed.'
