from pathlib import Path
import sys
import datetime as dt
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import refresh

def check(stamp,close,week):
    sessions,weeks=refresh.calendar(dt.datetime.fromisoformat(stamp).replace(tzinfo=refresh.NEW_YORK))
    assert sessions[-1]==close and weeks[-1]==week,(stamp,sessions[-1],weeks[-1])
    assert '2026-12-17' not in weeks
check('2026-12-18T17:59','2026-12-17','2026-12-11')
check('2026-12-18T18:00','2026-12-18','2026-12-18')
check('2026-12-25T19:00','2026-12-24','2026-12-24')
check('2026-04-03T19:00','2026-04-02','2026-04-02')
check('2027-04-23T21:00','2027-04-23','2027-04-23')
print('PASS regular session, weekly cutoff, holidays and stale Thursday')
