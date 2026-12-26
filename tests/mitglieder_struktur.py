"""Änderung 2.035: Ausgelagerte Mitgliederabläufe strukturell vergleichen."""
import ast
import copy


def methoden_als_funktionen(basis, originalfunktionen):
    # Änderung: Nur Zugriffe über self und self.anwendung zurückführen.
    baum = ast.parse((basis / 'anwendung' / 'mitglieder_ui.py').read_text(encoding='utf-8'))
    # Änderung: Exakte Protokollrahmen prüfen; ursprüngliche Fachkörper zurückführen.
    from tests.protokoll_struktur import protokoll_rahmen_pruefen
    protokoll_rahmen_pruefen(baum, 'mitglieder_ui')
    original = ast.parse((basis.parent / '_Vorlagen' / 'ana' / 'ana.py').read_text(encoding='utf-8-sig'))
    vorlagen = {k.name: k for k in original.body if isinstance(k, (ast.FunctionDef, ast.AsyncFunctionDef))}
    klasse = next(k for k in baum.body if isinstance(k, ast.ClassDef))

    class NamenZurueckfuehren(ast.NodeTransformer):
        def visit_Attribute(self, knoten):
            if isinstance(knoten.value, ast.Name) and knoten.value.id == 'self':
                return ast.copy_location(ast.Name(id=knoten.attr, ctx=knoten.ctx), knoten)
            if (isinstance(knoten.value, ast.Attribute) and knoten.value.attr == 'anwendung'
                    and isinstance(knoten.value.value, ast.Name) and knoten.value.value.id == 'self'):
                return ast.copy_location(ast.Name(id=knoten.attr, ctx=knoten.ctx), knoten)
            return self.generic_visit(knoten)

    def globale_ergaenzen(vorlage, neu):
        # Änderung: Auch Deklarationen in verschachtelten Dialogfunktionen und
        # with-Blöcken nur im Prüfspeicher wieder an ihre bisherige Stelle setzen.
        for feld, wert in ast.iter_fields(vorlage):
            if isinstance(wert, list):
                ziel = getattr(neu, feld, [])
                for index, element in enumerate(wert):
                    if isinstance(element, ast.Global):
                        ziel.insert(index, copy.deepcopy(element))
                    elif isinstance(element, ast.AST) and any(isinstance(k, ast.Global) for k in ast.walk(element)):
                        assert index < len(ziel) and type(ziel[index]) is type(element)
                        globale_ergaenzen(element, ziel[index])
            elif isinstance(wert, ast.AST) and any(isinstance(k, ast.Global) for k in ast.walk(wert)):
                globale_ergaenzen(wert, getattr(neu, feld))

    # Änderung 2.035: Auch asynchrone Adapter vollständig gegen das Original prüfen.
    haupt = ast.parse((basis / 'anwendung' / 'oberflaeche.py').read_text(encoding='utf-8'))
    adapter = {k.name: k for k in haupt.body if isinstance(k, (ast.FunctionDef, ast.AsyncFunctionDef))}
    funktionen = {}
    for methode in klasse.body:
        if not isinstance(methode, (ast.FunctionDef, ast.AsyncFunctionDef)) or methode.name == '__init__':
            continue
        assert methode.args.args[0].arg == 'self'
        funktion = NamenZurueckfuehren().visit(copy.deepcopy(methode))
        # Änderung nach 2.049: Nur die beiden ausdrücklich neuen Serienbriefzeilen ausnehmen.
        if methode.name == 'serienbrief_dialog':
            erlaubt = [ast.parse(quelle).body[0] for quelle in (
                'fettmarkierungen_anwenden(document)',
                "ui.label('Fettdruck in Betreff und Brieftext: <bold>TEXT</bold> (auch mit Platzhaltern).')")]
            class FormatierungAusnehmen(ast.NodeTransformer):
                def visit_Expr(self, knoten):
                    if any(ast.dump(knoten) == ast.dump(e) for e in erlaubt):
                        return None
                    return self.generic_visit(knoten)
            for e in erlaubt:
                assert sum(ast.dump(k) == ast.dump(e) for k in ast.walk(funktion)) == 1
            funktion = FormatierungAusnehmen().visit(funktion)
            # Änderung: Dialog und Einzelbrief bis zum Schreiben weiter gegen die Vorlage prüfen.
            # Fortschritt, Fehler und Gesamtdatei haben einen eigenen Ablauf.
            for index, neu in enumerate(funktion.body):
                if not isinstance(neu, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    continue
                if neu.name not in ('serienbrief_erstellen', 'serienbrief_process'):
                    continue
                alt = next(k for k in vorlagen[methode.name].body
                           if isinstance(k, ast.FunctionDef) and k.name == neu.name)
                if neu.name == 'serienbrief_erstellen':
                    schleife = next(k for k in neu.body if isinstance(k, ast.For))
                    original = next(k for k in alt.body if isinstance(k, ast.For))
                    assert ast.unparse(schleife.iter) == 'mitglieder'
                    assert ast.unparse(neu.body[1]) == 'mitglieder = list(mitglieder_tabelle)'
                    for a, b in zip(schleife.body[3:-4], original.body[3:-2], strict=True):
                        assert ast.dump(a) == ast.dump(b)
                    assert ast.dump(schleife.body[0]) == ast.dump(original.body[0])
                else:
                    assert isinstance(neu, ast.AsyncFunctionDef)
                    assert 'await run.io_bound(serienbrief_erstellen, betreff, text)' in ast.unparse(neu)
                    for a, b in zip(neu.body[:4], alt.body[1:5], strict=True):
                        assert ast.dump(a) == ast.dump(b)
                funktion.body[index] = copy.deepcopy(alt)
                funktion.body[index].body = [k for k in funktion.body[index].body if not isinstance(k, ast.Global)]
        # Änderung: Autorisierte Exportabsicherung prüfen; Fachkörper weiter vergleichen.
        from tests.export_struktur import export_dekoratoren_pruefen
        export_dekoratoren_pruefen(funktion)
        funktion.args.args = funktion.args.args[1:]
        funktion.decorator_list = copy.deepcopy(vorlagen[methode.name].decorator_list)
        # Änderung: Schreibschutz vor dem Vorlagenvergleich prüfen.
        if methode.name == 'mitglieder_ui':
            # Änderung: Nur die zusätzliche Buttonanzeige aus dem Vorlagenvergleich entfernen.
            for block in ast.walk(funktion):
                if isinstance(block, ast.With):
                    block.body = [k for k in block.body if not ast.unparse(k).startswith(
                        ('serienbrief_progress = ButtonFortschritt(button_serienbrief)',
                         'serienbrief_progress.anzeige.props('))]
            werte = [v for d in ast.walk(funktion) if isinstance(d, ast.Dict)
                     for k, v in zip(d.keys, d.values) if getattr(k, 'value', None) == 'editable']
            assert len(werte) == 1 and werte[0].value is False
            werte[0].value = True
        globale_ergaenzen(vorlagen[methode.name], funktion)
        assert ast.dump(funktion) == ast.dump(vorlagen[methode.name])
        erwartet = copy.deepcopy(vorlagen[methode.name])
        aufruf = 'return ' + ('await ' if isinstance(funktion, ast.AsyncFunctionDef) else '')
        aufruf += 'mitglieder_ansicht.' + methode.name + '(' + ', '.join(a.arg for a in erwartet.args.args) + ')'
        quelle = ('async ' if isinstance(funktion, ast.AsyncFunctionDef) else '') + 'def adapter():\n    ' + aufruf
        erwartet.body = ast.parse(quelle).body[0].body
        if methode.name == 'mitglieder_ui':
            erwartet.body = ast.parse('global mitglieder_ansicht\nmitglieder_ansicht = MitgliederOberflaeche(sys.modules[__name__])\n' + aufruf).body
        assert ast.dump(adapter[methode.name]) == ast.dump(erwartet)
        if isinstance(funktion, ast.FunctionDef):
            funktionen[funktion.name] = funktion
    return funktionen
