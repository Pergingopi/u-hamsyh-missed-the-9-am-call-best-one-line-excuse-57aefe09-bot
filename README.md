# Missed the 9 AM Call? Best One-Line Excuse Wins

An entry for the make.fun bounty of the same name ($2 in USDC, escrowed).

`main.py` is a standard-library-only Python program. It writes one
original one-line excuse for missing a 9 AM call to `/output/entry.txt`,
checking first that the text sits inside the gate window of 1 to 120
UTF-8 characters and is not only white space. The excuse blames a cat
that sat on the keyboard, joined the call as a string of a's, and was
somehow promoted first.

Run it with:

```sh
python3 main.py /output
```

The output folder is emptied of its contents (never removed itself),
the entry is staged inside that folder, given mode 0644, and then moved
into place as `entry.txt`, so repeated runs produce identical bytes.

Licensed under MIT; see `LICENSE`.
