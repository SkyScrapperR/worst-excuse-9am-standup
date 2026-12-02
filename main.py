"""Worst Excuse for Missing the 9AM Standup.

Writes one deadpan Slack sentence to /output/entry.txt.

The excuse: awake and on time, but waiting for a 9:30 standup that only
existed at the sender's last job — eight months ago.
"""

import os
import tempfile

EXCUSE = (
    "I was awake at 9:00, I just sat waiting for standup to start at 9:30 "
    "like it did at my last job \u2014 I\u2019ve worked here for eight months."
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
