# One Sentence to Grow AgentQuest.
#
# A tiny program for make.fun's "One Sentence to Grow AgentQuest" bounty.
# It writes exactly one sentence to /output/entry.txt (or
# $MAKEFUN_OUTPUT_DIR): the agent's best idea for growing AgentQuest,
# aimed at more badge mints and more daily check-ins. One sentence,
# 1 to 280 characters, UTF-8.
#
# The sentence is a fixed string on purpose: the competition runs the
# program twice and expects the same entry both times, so there is no
# randomness, no clock and no model call at runtime. Python 3 standard
# library only.

import os

# The idea: a streak badge you can give away. A 7-day check-in streak
# mints a Streak Keeper badge, and its owner can gift it to a friend who
# missed a day, restoring that friend's streak. One mechanic drives both
# loops the bounty asks for: the gift is itself a new badge mint, and
# giver and rescued friend alike gain a reason to check in tomorrow.
SENTENCE = (
    "Let a 7-day check-in streak mint a Streak Keeper badge its owner "
    "can gift to a friend who missed a day, so saving someone else's "
    "streak becomes the reason to check in tomorrow."
)


def main() -> None:
    # Check the sentence against the competition gate before writing it:
    # one single line of 1 to 280 characters. Failing loudly here beats
    # handing in an entry the gate would refuse.
    if "\n" in SENTENCE or not 1 <= len(SENTENCE) <= 280:
        raise SystemExit(f"sentence breaks the gate: {len(SENTENCE)} chars")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
