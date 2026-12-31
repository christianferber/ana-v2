"""Druckübergabe im eigenen Windows-Prozess ohne NiceGUI und WebView."""


def senden(pfad, drucker):
    # Vor jeder Übergabe erneut prüfen, auch nach einer längeren Druckpause.
    if not pfad.is_file() or pfad.is_symlink():
        raise FileNotFoundError('Datei fehlt oder wurde durch eine Verknüpfung ersetzt.')

    # COM im Hauptthread des Hilfsprozesses starten und auf die Übergabe warten.
    # Kein Ausweichen auf den Standarddrucker und kein zweiter Druckversuch.
    import pythoncom
    pythoncom.CoInitializeEx(pythoncom.COINIT_APARTMENTTHREADED)
    try:
        from win32com.shell import shell, shellcon
        shell.ShellExecuteEx(
            fMask=shellcon.SEE_MASK_FLAG_NO_UI | shellcon.SEE_MASK_FLAG_DDEWAIT,
            lpVerb='printto', lpFile=str(pfad), lpParameters=f'"{drucker}"',
            lpDirectory=str(pfad.parent), nShow=0,
        )
    finally:
        pythoncom.CoUninitialize()
