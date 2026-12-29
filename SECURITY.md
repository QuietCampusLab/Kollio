# Security and download verification

Download KOLLIO only from the [official GitHub Releases page](https://github.com/QuietCampusLab/Kollio/releases).

This guide records two different kinds of fingerprints. **Do not compare them with each other:** an APK checksum identifies the exact bytes of one APK file; a signing-certificate fingerprint identifies the certificate used to sign an APK.

## 1. APK file SHA-256 checksums

The SHA-256 values below match the file identifiers in the VirusTotal report links supplied for the newly rebuilt release APKs. The file hash is the report identifier; still recalculate the checksum of the exact APK downloaded from GitHub before publishing or installing it. Do not reuse checksums from the previous builds.

### KOLLIO v1.0.0

**GitHub release asset:** `KOLLIO v1.0.0.apk` (check the exact asset filename on the release page)

**SHA-256:**

```text
FCA3E297985EA58208B4CFD1498467809A923167DAA6043EAF2E32CBC83A4946
```

[VirusTotal report for KOLLIO v1.0.0](https://www.virustotal.com/gui/file/fca3e297985ea58208b4cfd1498467809a923167daa6043eaf2e32cbc83a4946?nocache=1)

### KOLLIO v1.0.1

**GitHub release asset:** `KOLLIO.v1.0.1.apk`

**SHA-256:**

```text
90F491F1078C0ED82C4C0AD5F6CB0FD334861208F13E8808E714FF5E9C89DA44
```

[VirusTotal report for KOLLIO v1.0.1](https://www.virustotal.com/gui/file/90f491f1078c0ed82c4c0ad5f6cb0fd334861208f13e8808e714ff5e9c89da44?nocache=1)

MD5 and SHA-1 APK-file checksums are intentionally not listed here because new values for these rebuilt APK files were not provided. The earlier builds' MD5 and SHA-1 values must not be reused.

### Verify the downloaded APK on Windows

Run the command for the exact filename you downloaded:

```powershell
Get-FileHash -LiteralPath ".\KOLLIO.v1.0.1.apk" -Algorithm SHA256
```

For MD5 and SHA-1 as well:

```powershell
"MD5", "SHA1", "SHA256" | ForEach-Object {
    Get-FileHash -LiteralPath ".\KOLLIO.v1.0.1.apk" -Algorithm $_
}
```

For v1.0.0, replace the filename with the exact v1.0.0 APK filename. In Command Prompt, run:

```cmd
certutil -hashfile "KOLLIO.v1.0.1.apk" SHA256
```

On Linux, run `sha256sum KOLLIO.v1.0.1.apk`. On macOS, run `shasum -a 256 KOLLIO.v1.0.1.apk`.

The checksum you calculate locally must match the corresponding SHA-256 above. If it does not, do not install or distribute that file until the mismatch is explained. A VirusTotal page is a scan reference, not a guarantee that an app is safe; review the current detections and scan date on the report page.

## 2. Android signing-certificate fingerprints

The following signing-certificate fingerprints were obtained with `apksigner verify --print-certs` from the newly rebuilt KOLLIO v1.0.0 and v1.0.1 APKs. **All three matched across those two APKs.** The certificate subject and signer metadata are deliberately omitted from this public document; they are not required to compare the fingerprints.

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

Compare the reported certificate MD5, SHA-1 and SHA-256 digests with the values above. Repeat for another release APK to check signing-certificate continuity.

When the same signing certificate is used, its certificate fingerprints remain the same. APK checksums normally change when the APK contents change, even if the signing certificate remains the same.

### Important: certificate change from the earlier builds

These KOLLIO fingerprints belong to the newly rebuilt v1.0.0 and v1.0.1 APKs. They are different from the certificate used by the earlier APK builds. Android normally requires an installed app update to be signed by the same certificate, or by a correctly configured signing-certificate rotation lineage. Users with an older build may not be able to install one of these newly signed APKs as a normal in-place update. Test the upgrade path before replacing public release assets; do not advise users to uninstall until they understand that uninstalling can remove app data.

**Keep the private signing key safe.** Never upload the `.jks` or `.keystore` file, its passwords, or signing secrets to GitHub. Keep secure backups because future updates must use the same key or a properly configured rotation lineage to preserve the normal Android update path.

## 3. Report a security issue

Do not publish exploit details, credentials, student identifiers, QR codes or private records in a public issue. Use [KOLLIO Issues](https://github.com/QuietCampusLab/Kollio/issues) to ask for a private way to report the concern; do not include sensitive details in the public post.
