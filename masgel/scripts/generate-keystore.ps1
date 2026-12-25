param([string]$Out='masgel-release.p12')
if (Test-Path $Out) { throw 'Will not overwrite existing keystore' }
keytool -genkeypair -keystore $Out -storetype PKCS12 -alias masgel -keyalg RSA -keysize 4096 -validity 10000 -dname 'CN=MasGel Project,O=MasGel Project'
if ($LASTEXITCODE -ne 0) { throw 'keytool failed' }
keytool -list -v -keystore $Out -alias masgel
