#!/usr/bin/env python3
"""Task 1 - genere un ciphertext monoalphabetique unique par sandbox.

usage: gen_freq.py <flag> <fichier_sortie>

Le texte (anglais, minuscules, sans ponctuation, espaces conserves) est
chiffre avec une substitution aleatoire (comme `tr` dans l'enonce SEED).
La derniere phrase contient le flag : les lettres du flag sont substituees en
conservant leur casse, les chiffres ne sont pas chiffres (comme avec tr).
La cle et le clair ne sont ecrits nulle part.
"""
import random
import sys

ARTICLE = """
the art of hiding messages is much older than the computer and perhaps older
than writing itself long before anyone dreamed of electronic networks people
who wanted to keep a secret had to rely on clever tricks of language and
paper one of the simplest tricks was to replace every letter of a message by
another letter according to a fixed table the person who knew the table could
read the message easily while everyone else saw only a meaningless jumble of
symbols this method is called a substitution cipher and for many centuries it
was believed to be strong enough to protect the letters of kings and generals

the weakness of the method was discovered by scholars who studied the habits
of language they noticed that in any long text some letters appear far more
often than others in english the letter e is the most common followed by t
a o and n while letters such as q x and z are rare a substitution cipher does
not change these habits it only changes the names of the letters so the most
frequent symbol in the secret message very probably stands for the letter e
and the second most frequent symbol is probably the letter t this simple
observation is the heart of frequency analysis and it allowed patient readers
to break messages that had been thought unbreakable for hundreds of years

an attacker does not need to stop at single letters pairs of letters also
have a typical frequency the combination th is very common and so are he in
and er short words give even more help the word the is by far the most common
word of three letters and a lone letter standing between two spaces is almost
always an a or an i once a few letters are known the rest of the message
begins to appear like a puzzle where every solved piece makes the next one
easier to place and after an hour or two of careful work the whole text
becomes readable

modern ciphers are designed to avoid exactly this kind of weakness a good
encryption algorithm hides the statistical habits of the language so that the
output looks like random noise but even a strong algorithm can be used badly
a programmer who chooses the wrong mode of operation or who reuses a value
that should have been used only once can leave a door open for the attacker
history teaches the same lesson again and again the mathematics of a cipher
may be sound while the way it is used is full of mistakes and it is usually
the mistakes that are exploited by those who wish to read what was meant to
stay private

students of security therefore learn two things at the same time they learn
how the algorithms work and they learn how people misuse them by breaking a
simple cipher with nothing more than a pencil and a table of letter counts
a student understands why secrecy cannot depend on the hope that nobody will
look closely at the message the attacker will look closely and the attacker
is patient

if you have read this far then you have probably recovered most of the key
the last sentence of this article hides the flag of this exercise
the flag of this exercise is
""".strip()


def main():
    flag, out = sys.argv[1], sys.argv[2]
    letters = "abcdefghijklmnopqrstuvwxyz"
    rnd = random.SystemRandom()
    perm = rnd.sample(letters, len(letters))
    while any(a == b for a, b in zip(letters, perm)):   # pas de point fixe
        perm = rnd.sample(letters, len(letters))
    table = {}
    for a, b in zip(letters, perm):
        table[a] = b
        table[a.upper()] = b.upper()
    text = " ".join(ARTICLE.split()) + " " + flag
    cipher = "".join(table.get(c, c) for c in text)
    lines, cur = [], ""
    for w in cipher.split(" "):
        if len(cur) + len(w) + 1 > 70:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    with open(out, "w") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
