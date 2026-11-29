"""Compatibility entry point; canonical engine: assessment-extraction/extract_results.py."""
from pathlib import Path
import runpy
_namespace = runpy.run_path(str(Path(__file__).resolve().parent / 'assessment-extraction' / 'extract_results.py'))
globals().update({k: v for k, v in _namespace.items() if not k.startswith('__')})
if __name__ == '__main__':
    raise SystemExit(main())
