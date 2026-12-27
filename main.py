# Candidates considered (lessons: Sorry opening as entry ticket, joke
# after; self-confession reversal + cost; concrete number/time evidence;
# present-tense action ending on a scene; avoid snooze/GPS/pet/elevator/
# grandma clusters; <=160 chars):
# 1. Sorry I'm late - I put my keys in my coat, my coat in the wash,
#    and now I'm standing at the laundromat in one shoe watching my bus
#    roll past the window. (chosen: the disaster is self-inflicted in
#    two steps, keys gone fits the brief, ends on a present-tense
#    visual - one shoe, bus leaving without me)
# 2. Sorry, running late - I set 6:45 for the gym, woke at 6:45, and
#    I'm eating toast over the sink in yesterday's shirt while my
#    calendar sends its third reminder. (rejected: alarm-adjacent,
#    the cost is only embarrassment, no irreversible loss)
# 3. Sorry - my 7:10 train just left with my bag and my laptop; I'm on
#    the platform holding a coffee, waving at my own backpack through
#    the window. (rejected: strong image, but losing a laptop reads
#    more stressful than funny, and the train did the damage, not me)
import os

LINE = (
    "Sorry I'm late \u2014 my keys are in my coat, my coat is in the wash, "
    "and at 8:03 I'm standing in the laundromat in one shoe, waving at "
    "my bus through the glass."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
