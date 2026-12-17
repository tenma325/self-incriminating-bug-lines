"""自分が犯人だと一目で分かるバグ報告の件名を書くプログラム。

バグ報告の件名は本来、ソフトの不具合を端的に
伝えるためのものだが、このエントリーでは報告者
本人が原因であることが件名だけで透けて見える
一行を目指した。アプリが保存してくれないと
訴えながら、実はスクリーンショットに向かって
三日間入力し続けていた、という構図である。
読んだ瞬間に「それはアプリのせいではない」と
分かる落差が、この一行の笑いの核になっている。
"""

from pathlib import Path

ENTRY = "BUG: The app won't save anything - I've been typing into a screenshot of it for three days and only just noticed."


def culprit_is_reporter(text: str) -> bool:
    """Return True when the line blames the reporter, not the app.

    The joke only works if the subject line quietly admits
    that the person filing the ticket caused the problem,
    so this check looks for the screenshot confession that
    gives the reporter away.
    """
    return "screenshot" in text and "typing into" in text


def reads_in_one_breath(text: str = ENTRY) -> bool:
    """Return True when the line stays a single quick line.

    A bug subject line has to land in one breath, so the
    entry must be one line with no newline hiding inside
    it and short enough to scan at a glance.
    """
    return "\n" not in text and len(text) <= 200


def days_lost_note(text: str = ENTRY) -> str:
    """Return a note on how long the mistake went unnoticed.

    Three days of typing into a picture of the app is the
    quiet second punchline, and this note keeps that span
    visible next to the line itself.
    """
    if "three days" in text:
        return "unnoticed-for-three-days"
    return "unnoticed-briefly"


def ticket_tone_note() -> str:
    """Return a note on the tone of the fake ticket.

    Real bug reports open with a flat BUG prefix and only
    confess by accident, so this note records that the
    formal prefix stays while the confession leaks out
    in the same breath.
    """
    return "Formal prefix, accidental confession: the tone is the tell."


def main() -> None:
    assert culprit_is_reporter(ENTRY)
    print(ticket_tone_note())
    assert reads_in_one_breath()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({len(ENTRY)} chars, {days_lost_note()})")


if __name__ == "__main__":
    main()
