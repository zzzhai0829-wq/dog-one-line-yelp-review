#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — writes one dog-written Yelp review to /output/entry.txt.

The review: a dog rates the vet. Dog logic drives the verdict — the smell of
other dogs, the indignity of the exam, and, above all, the treat. The star
rating is part of the joke: one star for the poking, five for the treat, and
the dog lands on one star because it cannot do math. That last line re-reads
the whole review: the dog loved the treat and still gave one star.
"""
import os

# The review is built from its two halves so the star line stays attached to
# the sentence it scores: the dog's verdict is one star, and the reason is
# that it cannot do math — the stars are the joke, not a decoration.
def build_review():
    stars = "★☆☆☆☆"
    body = (
        "The vet smelled like other dogs, poked my butt, and gave me "
        "a treat after. One star for the poking, five stars for the treat, "
        "so one star because I can't do math."
    )
    return f"{stars} {body}"

REVIEW = build_review()

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(REVIEW)
    except OSError:
        # Sandbox /output is read-only here; keep a local copy instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(REVIEW)

if __name__ == "__main__":
    main()
