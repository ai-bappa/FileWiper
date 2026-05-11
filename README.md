# FileWiper - Secure File Deletion Application

**FileWiper** is a professional-grade secure file and folder deletion application optimized for SSDs. It features 12 different deletion methods to ensure complete and irreversible file removal.

## Features

### 12 Deletion Methods

1. **Single Pass Overwrite** - Fast single-pass with random data (Best for quick deletions)
2. **Triple Pass Overwrite** - DoD 5220.22-M military standard (3 passes)
3. **Seven Pass Overwrite** - Gutmann method (7 passes - strong security)
4. **Custom Multi-Pass (10x)** - 10-pass overwrite (Strongest standard method)
5. **Zero-Fill Method** - Overwrite with zeros only (Fast, SSD-friendly)
6. **Random Data Fill (5x)** - 5-pass random data (Balanced approach)
7. **SSD TRIM Secure** - Windows SSD-aware TRIM deletion (Optimal for SSDs)
8. **Free Space Wiper** - Securely wipe free space on drive (CIPHER integration)
9. **Full Drive Wiper** - Complete secure wipe of entire drive (DESTRUCTIVE!)
10. **Metadata Overwrite** - Overwrite filename and metadata
11. **Hybrid Method** - Combine triple-pass + TRIM (Best for SSD)
12. **System Clean** - Deep deletion with system cleanup (5-pass + cleanup)

### Additional Features

- ✓ File-by-file deletion
- ✓ Recursive folder deletion
- ✓ Free space wiping
- ✓ Full drive wiping capability
- ✓ Real-time progress tracking
- ✓ Deletion verification
- ✓ Detailed logging system
- ✓ GUI interface (user-friendly)
- ✓ Multi-threaded operations
- ✓ Windows CIPHER integration
- ✓ SSD TRIM support

## System Requirements

- **Operating System:** Windows 7 or later (Windows 10/11 recommended)
- **Processor:** Any modern processor
- **RAM:** 512 MB minimum, 2 GB recommended
- **Disk Space:** 100 MB for installation
- **Storage:** SSD or HDD

## Installation

### Option 1: Using Pre-built EXE (Recommended)

1. Download `filewiper.exe` from the `dist` folder
2. Double-click to run
3. No installation required

### Option 2: Building from Source

**Requirements:**
- Python 3.8 or later
- PyInstaller

**Steps:**

1. Extract the FileWiper package
2. Open Command Prompt in the FileWiper directory
3. Run: `build.bat`
4. Wait for the build to complete
5. `filewiper.exe` will be created in the `dist` folder

**Manual Build:**
```batch
pip install -r requirements.txt
pyinstaller --onefile --windowed filewiper.py
```

## Usage Guide

### Basic Usage

1. **Launch Application:** Double-click `filewiper.exe`
2. **Select Target:** Click "Browse File" or "Browse Folder"
3. **Choose Method:** Select deletion method from the list
4. **Configure Options:**
   - Enable/Disable verification
   - Enable/Disable recursive deletion for folders
5. **Start Deletion:** Click "Start Deletion" button
6. **Confirm:** Click "Yes" on the confirmation dialog
7. **Wait:** Monitor progress in the log window
8. **Complete:** File/folder is securely deleted

### Recommended Methods by Use Case

| Use Case | Recommended Method | Reason |
|----------|-------------------|---------|
| Quick file deletion | Single Pass Overwrite | Fast, adequate for most cases |
| Sensitive data | Gutmann Method (7-pass) | High security, proven standard |
| SSD optimization | SSD TRIM Secure | Leverages SSD capabilities |
| Free space cleanup | Free Space Wiper | Removes recoverable data |
| Maximum security | Hybrid Method | Best of multiple approaches |
| Fast + secure | Multi-Pass (10x) | Strong method, optimized |
| Full drive wipe | Full Drive Wiper | Complete destruction (CAREFUL!) |

### Best Practices

1. **For SSDs:** Use "SSD TRIM Secure" or "Hybrid Method" for best results
2. **For Sensitive Data:** Use "Gutmann Method" or "Custom Multi-Pass"
3. **Regular Cleanup:** Use "Free Space Wiper" monthly
4. **Verification:** Always enable verification to confirm deletion
5. **Backup:** Never delete files you might need later

## Method Details

### Overwrite Methods Explained

- **Single Pass:** Quick, random data overwrites file once
- **DoD 5220.22-M (3-Pass):** Military standard, approved for classified data
- **Gutmann (7-Pass):** Academic standard, writes specific patterns
- **Multi-Pass (10+):** Each pass uses different patterns, maximum security

### SSD vs HDD Considerations

- **SSD:** Wear leveling means traditional overwrite less effective; TRIM is crucial
- **HDD:** Magnetic data is persistent; traditional overwrite highly effective
- **Hybrid:** Combines both approaches for maximum security

## Technical Details

### Overwrite Process

1. Open file in binary append mode
2. Write random/zero data in 1MB chunks
3. Repeat for number of passes selected
4. Truncate file size to 0
5. Remove directory entry
6. Optional TRIM command for SSD

### Security Features

- Cryptographically random data generation
- Multiple pass iterations
- Metadata overwriting
- Windows CIPHER integration
- Temporary filename changes
- Verification checks

## Troubleshooting

### Application won't start
- Ensure Windows 7 or later
- Try running as Administrator
- Check system antivirus isn't blocking

### Files still visible after deletion
- Ensure file wasn't opened during deletion
- Close any programs using the file
- Try different deletion method
- Check file permissions

### Permission errors
- Run FileWiper as Administrator
- Check file ownership
- Disable file sharing/sync services
- Check antivirus exclusions

### Free space wiper not working
- Ensure CIPHER utility is available
- Run as Administrator
- Check disk space available
- Try TRIM Secure method instead

## Logs and Reports

- Real-time logging in application window
- Timestamps for each operation
- Error messages with details
- Success/failure confirmation
- Progress percentage tracking

## Command Line Usage (Advanced)

```batch
filewiper.exe [path] [method]
```

Methods (by number):
- 1: Single Pass
- 2: Triple Pass (DoD)
- 3: Gutmann (7-Pass)
- 4: Multi-Pass (10x)
- 5: Zero-Fill
- 6: Random Data Fill
- 7: SSD TRIM
- 8: Free Space
- 9: Full Drive
- 10: Metadata
- 11: Hybrid
- 12: System Clean

## Performance Expectations

| File Size | Single Pass | Triple Pass | Gutmann | Multi-Pass 10x |
|-----------|-------------|-------------|---------|----------------|
| 1 MB | <1 sec | 2-3 sec | 5-7 sec | 15-20 sec |
| 100 MB | 1-2 sec | 5-10 sec | 15-30 sec | 1-2 min |
| 1 GB | 5-10 sec | 30-60 sec | 2-4 min | 5-10 min |
| 10 GB | 30-60 sec | 3-5 min | 15-30 min | 30-60 min |

*Performance varies by storage type, system specs, and other processes*

## Legal and Safety Warnings

⚠️ **IMPORTANT:**

1. **Irreversible:** Once deleted with FileWiper, files CANNOT be recovered
2. **Verify First:** Test on non-critical files first
3. **Admin Rights:** Some features require Administrator privileges
4. **Full Drive Wipe:** Will destroy all data on the drive - use with extreme caution
5. **Free Space Wiper:** Will use significant disk I/O
6. **Backup:** Always maintain backups of important data

## License

FileWiper is provided as-is. User assumes all responsibility for data deletion.

## Support and Issues

For issues or feature requests:
1. Check the troubleshooting section
2. Review the log messages for errors
3. Try with Administrator privileges
4. Restart the application

## Updates and Versions

**Version 1.0.0** - Initial Release
- 12 deletion methods
- GUI interface
- Real-time logging
- Progress tracking
- Deletion verification
- SSD optimization

---

**FileWiper - Secure File Deletion Made Simple**

*For maximum security on SSDs, use "SSD TRIM Secure" or "Hybrid Method"*
