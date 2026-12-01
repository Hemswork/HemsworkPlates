# Pasa todas las pruebas: python tests/run_all.py
import glob, os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
fails = []
for t in sorted(glob.glob(os.path.join(here, 'test_*.py'))):
    r = subprocess.run([sys.executable, t], capture_output=True, text=True, encoding='utf-8', errors='replace')
    ok = r.returncode == 0
    why = '' if ok else ((r.stderr.strip() or r.stdout.strip()).splitlines() or [''])[-1]
    print('%-32s %s %s' % (os.path.basename(t), 'OK' if ok else 'FALLA', why))
    if not ok:
        fails.append(t)
print('todo bien' if not fails else '%d con fallos' % len(fails))
sys.exit(1 if fails else 0)
