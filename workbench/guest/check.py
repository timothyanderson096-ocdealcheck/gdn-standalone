"""Run one fixed, operator-confirmed example against an isolated copy."""
import json
import os
import runpy
import sys
import traceback


def normal(value):
    return json.dumps(value, allow_nan=False, sort_keys=True, ensure_ascii=True, separators=(',', ':'))


def main():
    label, filename, function, args, expected = sys.argv[1:]
    sys.path.insert(0, os.getcwd())
    try:
        call = runpy.run_path(filename, run_name='__gdn_check__')[function]
        actual = normal(call(*json.loads(args)))
        ok = actual == expected
        print('Returned', actual[:480], 'Expected', expected[:480])
    except BaseException as exc:
        print('Could not run the example.', type(exc).__name__, str(exc)[:320])
        traceback.print_exc(limit=3)
        return 2
    print(('PASS ' if ok else 'FAIL ') + label)
    return int(not ok)


if __name__ == '__main__':
    raise SystemExit(main())
