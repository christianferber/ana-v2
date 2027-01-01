"""Nach 2.09.00: Prozessgrenze, relative Pfade und Fehler ohne Word prüfen."""
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from anwendung.wordprozess import _stapel


def probe(quelle, ziel, melden):
    # Nur der separate Prozess darf im Test in den Ausgabeordner schreiben.
    assert Path(quelle).is_absolute() and Path(ziel).is_absolute()
    assert Path(quelle, 'test.docx').is_file()
    melden(25)
    Path(ziel, 'prozess.txt').write_text(str(os.getpid()))
    melden(100)


def fehler(quelle, ziel, melden):
    # Ein Word-Fehler muss die bestehende Fehleranzeige erreichen.
    melden(25)
    raise OSError('Simulierter Exportfehler')


if __name__ == '__main__':
    # Auch in einer frischen Projektkopie ohne .lokal auf demselben Laufwerk testen.
    with TemporaryDirectory(dir=Path.cwd()) as temp:
        quelle = Path(temp, 'Briefe mit Umlauten ä')
        ziel = Path(temp, 'PDF')
        quelle.mkdir()
        ziel.mkdir()
        (quelle / 'test.docx').touch()
        quelle_relativ = os.path.relpath(quelle)
        ziel_relativ = os.path.relpath(ziel)
        werte = []
        try:
            _stapel(fehler, quelle_relativ, ziel_relativ, werte.append)
        except RuntimeError:
            assert werte == [25]
        else:
            raise AssertionError('Exportfehler wurde nicht gemeldet')
        werte.clear()
        _stapel(probe, quelle_relativ, ziel_relativ, werte.append)
        assert werte == [25, 100]
        assert int((ziel / 'prozess.txt').read_text()) != os.getpid()
    print('Word-Hilfsprozess, relative Pfade, Fortschritt und Wiederholung bestanden.')
