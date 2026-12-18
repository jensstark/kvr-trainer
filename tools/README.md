# Testwerkzeuge (Claude)
Erwartete Pfade: Repo in /home/claude/kvr-trainer, Werkzeuge nach /home/claude/work kopieren.
- mk.sh: baut /home/claude/work/test.html (mit window.__t = {GEN,next,Q,bs}) und prüft die Syntax per node --check
- rt.py (600 Fragen), b2.py (3000 Fragen, alle Generatoren), b.py (NOK): playwright mit /usr/bin/google-chrome
- hh5.py: rendert Hamburger Szenen (cases= anpassen) nach /tmp/hh5.png
- mob.py: Handy 390×844 @3x; rvh.py: Fahrzeugszenen
