"""Worst Excuse for Missing the 9AM Standup.

Writes one deadpan Slack sentence to /output/entry.txt.
"""

import os
import tempfile

EXCUSE = (
    "Sorry I missed standup \u2014 I joined at 9:00, sat on mute for twenty "
    "minutes, and only then realised I was alone in yesterday's meeting link."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Write atomically so a killed run never leaves a partial entry behind.
    fd, tmp = tempfile.mkstemp(dir="/output", prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(EXCUSE)
        os.replace(tmp, "/output/entry.txt")
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
