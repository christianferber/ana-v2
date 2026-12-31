"""Ab 2.09.00: Lokale Authenticode-Signatur für die fertige Windows-EXE."""
import hashlib
import os
from pathlib import Path
import subprocess

import pefile


# Nur der öffentliche Fingerabdruck gehört ins Projekt. PowerShell entschlüsselt
# das Kennwort selbst, damit es weder in Argumenten noch in Protokollen steht.
VORBEREITEN = r"""
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Security
$datei = $env:ANA_EXE
$erwartet = 'DA95604F6F5C7D53E032F3A191942A907D9482148E14898E2C45B6EA877A948A'
function Test-AnaZertifikat($zertifikat) {
    if (!$zertifikat) { throw 'Signatur fehlt.' }
    $sha = [Security.Cryptography.SHA256]::Create()
    $wert = [BitConverter]::ToString($sha.ComputeHash($zertifikat.RawData)).Replace('-', '')
    if ($wert -ne $erwartet) { throw 'Falsches ANA-Zertifikat.' }
    if ((Get-Date) -lt $zertifikat.NotBefore -or (Get-Date) -gt $zertifikat.NotAfter) {
        throw 'ANA-Zertifikat ausserhalb der Laufzeit.'
    }
}
"""

SIGNIEREN = r"""
$ordner = Join-Path $HOME 'Documents\Codex Secrets\ANA-Codesignatur-2036'
$daten = [IO.File]::ReadAllBytes((Join-Path $ordner 'Kennwort.dpapi'))
$bytes = [Security.Cryptography.ProtectedData]::Unprotect($daten, $null, 'CurrentUser')
$kennwort = New-Object Security.SecureString
try {
    foreach ($b in $bytes) { $kennwort.AppendChar([char]$b) }
    $kennwort.MakeReadOnly()
    $pfx = Join-Path $ordner 'ANA-Codesignatur-2036.pfx'
    $cert = [Security.Cryptography.X509Certificates.X509Certificate2]::new($pfx, $kennwort)
    Test-AnaZertifikat $cert
    if (!$cert.HasPrivateKey) { throw 'Privater Schluessel fehlt.' }
    Set-AuthenticodeSignature -LiteralPath $datei -Certificate $cert -HashAlgorithm SHA256 -IncludeChain Signer | Out-Null
} finally {
    if ($cert) { $cert.Dispose() }
    $kennwort.Dispose()
    [Array]::Clear($bytes, 0, $bytes.Length)
}
"""

# Windows prüft die Dateisignatur. Ein unbekannter Stamm ist bei unserem
# selbstsignierten Zertifikat zulässig, sofern nur diese Vertrauensprüfung fehlt.
PRUEFEN = r"""
$signatur = Get-AuthenticodeSignature -LiteralPath $datei
Test-AnaZertifikat $signatur.SignerCertificate
# Die eingebettete Signatur unabhängig vom lokalen Zertifikatspeicher prüfen.
$inhalt = [IO.File]::ReadAllBytes($datei)
$start = [int]$env:ANA_SIGNATURSTART
$laenge = [BitConverter]::ToInt32($inhalt, $start) - 8
$cms = New-Object Security.Cryptography.Pkcs.SignedCms
$cms.Decode([byte[]]$inhalt[($start+8)..($start+7+$laenge)])
$cms.CheckSignature($true)
if ($cms.SignerInfos.Count -ne 1) { throw 'Unerwartete Anzahl Signaturen.' }
Test-AnaZertifikat $cms.SignerInfos[0].Certificate
$daten = [BitConverter]::ToString($cms.ContentInfo.Content).Replace('-', '')
if (!$daten.EndsWith('060960864801650304020105000420' + $env:ANA_DATEIHASH)) {
    throw 'SHA-256 der EXE stimmt nicht mit der Signatur ueberein.'
}
if ($signatur.Status -ne 'Valid') {
    $kette = New-Object Security.Cryptography.X509Certificates.X509Chain
    $kette.ChainPolicy.RevocationMode = 'NoCheck'
    $null = $kette.Build($signatur.SignerCertificate)
    if ($signatur.Status -notin 'UnknownError','NotTrusted' -or
        $kette.ChainStatus.Count -ne 1 -or $kette.ChainStatus[0].Status -ne 'UntrustedRoot') {
        throw $signatur.StatusMessage
    }
    Write-Output 'Selbstsigniertes Zertifikat ohne Windows-Vertrauensstellung.'
}
"""


def dateihash(exe):
    # Authenticode lässt die PE-Prüfsumme, den Verzeichniseintrag der
    # Signatur und den Signaturblock am Dateiende beim Hashen aus.
    with pefile.PE(str(exe), fast_load=True) as pe:
        summe = pe.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum')
        eintrag = pe.OPTIONAL_HEADER.DATA_DIRECTORY[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_SECURITY']]
        position = eintrag.get_file_offset()
        start = eintrag.VirtualAddress
        if not (summe + 4 < position < start - 8 and start + eintrag.Size == exe.stat().st_size):
            raise ValueError('Fehlender oder ungültiger Signaturblock.')
    daten = exe.read_bytes()
    sha = hashlib.sha256(daten[:summe])
    sha.update(daten[summe + 4:position])
    sha.update(daten[position + 8:start])
    return str(start), sha.hexdigest().upper()


def codesignatur(exe, *, signieren=False):
    # Die Prüfung einer Kopie benötigt keinen Zugriff auf den privaten Schlüssel.
    powershell = Path(os.environ['SystemRoot']) / 'System32/WindowsPowerShell/v1.0/powershell.exe'
    aufruf = [powershell, '-NoProfile', '-NonInteractive', '-Command']
    umgebung = dict(os.environ, ANA_EXE=str(exe.resolve()))
    if signieren:
        subprocess.run(aufruf + [VORBEREITEN + SIGNIEREN], env=umgebung, check=True)
    umgebung['ANA_SIGNATURSTART'], umgebung['ANA_DATEIHASH'] = dateihash(exe)
    subprocess.run(aufruf + [VORBEREITEN + PRUEFEN], env=umgebung, check=True)
