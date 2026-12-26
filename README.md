# MedPulse

This started as a watch face for my own wrist. I wanted the time in big numbers, an EKG line that actually moves, and my job title at the top. It turned out well enough that I'm now turning it into a free watch face for anyone who works in healthcare.

<img src="kadran/res/drawable-nodpi/preview.png" width="320" alt="MedPulse watch face with a large clock, a red EKG line, heart rate, battery and steps">

(That picture is a mock-up drawn on my computer. Real photos from the watch will replace it.)

You can change the color and pick your title: nurse, doctor, paramedic, midwife, pharmacist and so on, in English or Turkish. When you're not looking at it, the screen drops to a thin grey clock and everything moves a little each minute so it doesn't burn in.

The EKG line is just decoration. It beats once a second, along with the seconds, and has nothing to do with your heart. The heart rate number comes from the watch itself. Please don't use any of this for medical decisions.

## Can I install it?

Not from Google Play yet, I'm still testing it. If you don't mind building it yourself, it runs on watches with Wear OS 5 or newer.

## Building it

I build it on Windows. You'll need Python with Pillow, a JDK, the Android SDK (platform 36, build-tools 36.0.0) and a signing key.

The build script reads your own paths from `kadran/yerel.ps1`, which stays out of git. Create it like this:

```powershell
$sdk = "$env:LOCALAPPDATA\Android\Sdk"
$env:JAVA_HOME = 'C:\path\to\jdk'
$a = 'C:\path\to\your.jks'
$parola = 'your key password'
```

Then:

```powershell
python kadran\uret.py
powershell -ExecutionPolicy Bypass -File kadran\derle.ps1
```

You'll get `kadran/medpulse.apk`, which you can install on the watch with adb.

If you want to change the design, do it in `uret.py`. It writes `watchface.xml` and the text files, so anything you edit there by hand gets overwritten. File names and comments are in Turkish: *kadran* means watch face, *üret* means generate, *derle* means build.

Found a bug, or is your job missing from the list? Open an issue.

## License

MIT. Do what you like with it, just keep the [license](LICENSE) note.
