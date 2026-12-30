# Security and download verification

Download KOLLIO only from the [official GitHub Releases page](https://github.com/QuietCampusLab/Kollio/releases).

This guide explains two independent checks:

- **APK checksum:** confirms that your file is identical to the published release.
- **Signing-certificate fingerprint:** confirms which certificate signed the APK.

The two values are different by design and should not be compared with each other.

## 1. APK file SHA-256 checksums

### KOLLIO v1.0.1

**File:** `KOLLIO.v1.0.1.apk`

```text
90F491F1078C0ED82C4C0AD5F6CB0FD334861208F13E8808E714FF5E9C89DA44
```

[VirusTotal report](https://www.virustotal.com/gui/file/90f491f1078c0ed82c4c0ad5f6cb0fd334861208f13e8808e714ff5e9c89da44?nocache=1)

### KOLLIO v1.0.0

**File:** `KOLLIO.v1.0.0.apk`

```text
FCA3E297985EA58208B4CFD1498467809A923167DAA6043EAF2E32CBC83A4946
```

[VirusTotal report](https://www.virustotal.com/gui/file/fca3e297985ea58208b4cfd1498467809a923167daa6043eaf2e32cbc83a4946?nocache=1)

### Verify the downloaded APK on Windows

In PowerShell:

```powershell
Get-FileHash -LiteralPath ".\KOLLIO.v1.0.1.apk" -Algorithm SHA256
```

In Command Prompt:

```cmd
certutil -hashfile "KOLLIO.v1.0.1.apk" SHA256
```

On Linux, run `sha256sum KOLLIO.v1.0.1.apk`. On macOS, run `shasum -a 256 KOLLIO.v1.0.1.apk`. For v1.0.0, use `KOLLIO.v1.0.0.apk`.

The result must match the value above (letter case does not matter). If it does not, do not install the file. A VirusTotal report is a scan reference, not a guarantee of safety.

## 2. Android signing-certificate fingerprints

The official v1.0.0 and v1.0.1 APKs are signed with the same certificate.

**Certificate MD5**

```text
a7aa33e48d0b8921aa267b9d2281da71
```

**Certificate SHA-1**

```text
919b3f62a76b2a1c3edc1eb2e9a1873ed72672df
```

**Certificate SHA-256**

```text
7e23390da711aa2602c21f51abf660336e319abeba11329064f36a5defa36555
```

### Verify an APK's signing certificate

With Android SDK Build Tools installed, run:

```powershell
apksigner verify --print-certs "KOLLIO.v1.0.1.apk"
```

The reported digests should match the values above.

## 3. Report a security issue

Do not publish exploit details, credentials, student identifiers, QR codes or private records in a public issue. Use [KOLLIO Issues](https://github.com/QuietCampusLab/Kollio/issues) to ask for a private way to report the concern; do not include sensitive details in the public post.
