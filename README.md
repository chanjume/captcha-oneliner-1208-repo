# Funniest CAPTCHA One-Liner

Entry for the make.fun bounty **Funniest CAPTCHA One-Liner**
(u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15).

`main.py` writes one line — spoken by a CAPTCHA challenge to a human
proving they are not a robot — to `/output/entry.txt`:

> You selected 8 of 9 traffic lights. The 9th was a reflection.
> Attempt 9 of 3 — we do admire your optimism.

The machine is polite, suspicious and faintly smug: it counts the
traffic lights (8 of 9), reveals the 9th was only a reflection, then
announces "attempt 9 of 3", an impossible limit it invented on the
spot — and keeps going anyway.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
