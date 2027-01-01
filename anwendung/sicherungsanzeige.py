"""Änderung nach 2.05.00: Eigenständiges sichtbares Fortschrittsfenster beim Beenden."""
import multiprocessing
from queue import Empty


def fenster_anzeigen(meldungen, sichtbar):
    # Änderung: Tk im Hauptthread eines eigenen Prozesses betreiben, unabhängig von NiceGUI.
    import tkinter as tk
    from tkinter import ttk

    root = None
    try:
        root = tk.Tk()
        root.withdraw()
        # Nach 2.10.00: Auch Vorprüfung und Abschluss ohne neue ZIP anzeigen.
        root.title('ANA – Programm wird beendet')
        x = max(0, (root.winfo_screenwidth() - 510) // 2)
        y = max(0, (root.winfo_screenheight() - 170) // 2)
        root.geometry(f'510x170+{x}+{y}')
        root.resizable(False, False)
        root.attributes('-topmost', True)
        root.protocol('WM_DELETE_WINDOW', lambda: None)
        ttk.Label(root, text='ANA wird beendet. Bitte warten …').pack(padx=20, pady=(20, 10))
        text = ttk.Label(root, text='Sicherungseinstellungen werden geprüft …')
        text.pack(padx=20, pady=5)
        balken = ttk.Progressbar(root, maximum=100)
        balken.pack(fill='x', padx=20, pady=10)
        balken.configure(mode='indeterminate')
        balken.start(15)
        root.deiconify()
        root.lift()
        root.update()
        if root.winfo_viewable():
            sichtbar.set()

        def aktualisieren():
            nachricht = None
            try:
                while True:
                    nachricht = meldungen.get_nowait()
                    # Nach 2.10.00: Kurze Prüfschritte lesbar lassen. Nur schnell
                    # aufeinanderfolgende Prozentwerte zusammenfassen.
                    if nachricht[0] is None:
                        break
            except Empty:
                pass
            if nachricht is not None:
                wert, status, fertig, fehler = nachricht
                # Ohne messbaren Fortschritt keine Prozentzahl vortäuschen.
                if wert is None:
                    text.configure(text=status)
                else:
                    balken.stop()
                    balken.configure(mode='determinate', value=wert * 100)
                    text.configure(text=status + f'  {int(wert * 100)} %')
                if fertig:
                    if fehler:
                        root.quit()
                    else:
                        balken.stop()
                        balken.configure(mode='determinate', value=100)
                        root.after(1200, root.quit)
                    return
            root.after(450 if nachricht and nachricht[0] is None else 75, aktualisieren)

        root.after(0, aktualisieren)
        root.mainloop()
    finally:
        if root is not None:
            root.destroy()


class Sicherungsanzeige:
    # Änderung: Nur Status übermitteln, keine UI-Zugriffe aus dem Sicherungsthread.
    def __init__(self):
        kontext = multiprocessing.get_context('spawn')
        self.meldungen = kontext.Queue()
        self.sichtbar = kontext.Event()
        self.prozess = kontext.Process(target=fenster_anzeigen,
                                      args=(self.meldungen, self.sichtbar),
                                      name='ANA-Sicherungsanzeige')

    def starten(self):
        self.prozess.start()
        # Änderung: Die Sicherung erst nach dem sichtbaren Fenster beginnen lassen.
        return self.sichtbar.wait(8) and self.prozess.is_alive()

    # Nach 2.10.00: Einzelne Prüfschritte über denselben Kanal melden.
    def aktivitaet(self, text, *, fertig=False, fehler=False):
        return self._senden((None, text, fertig, fehler))

    def aktualisieren(self, status):
        return self._senden((status.wert, status.text, status.fertig, bool(status.fehler)))

    def _senden(self, nachricht):
        try:
            if self.prozess.is_alive():
                self.meldungen.put(nachricht)
                return True
        except (OSError, ValueError):
            pass
        return False

    def schliessen(self):
        # Änderung: Abschlussanzeige abwarten und ausschließlich den eigenen Fensterprozess bereinigen.
        if self.prozess.pid is not None:
            self.prozess.join(timeout=5)
            if self.prozess.is_alive():
                self.prozess.terminate()
                self.prozess.join(timeout=3)
        self.meldungen.cancel_join_thread()
        self.meldungen.close()
