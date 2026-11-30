"""Make an offline backup of Budget Lens: the full Git history plus the private folders
that are deliberately kept off GitHub.

    python tools/backup.py "D:/Backups/Budget Lens"

Creates, in the target folder:
  budget-lens-<date>.bundle       every branch, tag and commit (restore: git clone <file>)
  budget-lens-private-<date>.zip  the private folders listed in PRIVATE below

Keep at least one copy on a different disk or a USB drive, and ideally one in cloud
storage, so a single disk failure or a lost laptop cannot take everything.
"""
import datetime as dt
import pathlib
import subprocess
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
PRIVATE = ['outreach', 'review', 'docs/private', 'data/raw', 'data/processed']


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    dest = pathlib.Path(sys.argv[1]).resolve()
    if ROOT in dest.parents or dest == ROOT:
        sys.exit('Choose a folder outside the repository.')
    dest.mkdir(parents=True, exist_ok=True)
    stamp = dt.date.today().isoformat()

    bundle = dest / f'budget-lens-{stamp}.bundle'
    subprocess.run(['git', '-C', str(ROOT), 'bundle', 'create', str(bundle), '--all'], check=True)
    subprocess.run(['git', '-C', str(ROOT), 'bundle', 'verify', str(bundle)], check=True,
                   stdout=subprocess.DEVNULL)

    archive = dest / f'budget-lens-private-{stamp}.zip'
    count = 0
    with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as z:
        for folder in PRIVATE:
            base = ROOT / folder
            if not base.exists():
                continue
            for f in sorted(base.rglob('*')):
                if f.is_file():
                    z.write(f, f.relative_to(ROOT).as_posix())
                    count += 1
    with zipfile.ZipFile(archive) as z:
        if z.testzip() is not None:
            sys.exit('Zip check failed.')

    print(f'Git history: {bundle} ({bundle.stat().st_size // 1024} KB, verified)')
    print(f'Private files: {archive} ({count} files, verified)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
