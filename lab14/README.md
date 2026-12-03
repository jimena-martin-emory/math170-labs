# Lab 14: Paying Off a Credit Card

**MATH 170 — Introduction to Scientific Computing**
**Fall 2026**

Build a family of classes that follows a credit card balance month by month: a
base class with a method that every subclass must define, and three subclasses
that each define it their own way, for paying the minimum, paying the same
amount every month, and paying the minimum plus a little more. Then find out
what paying only the minimum really costs.

Everything in this lab comes from **§9.1–9.3**: class hierarchies and
inheritance, `super()`, and a base class with a method that every subclass must
define.

**Due at the end of lab, Friday December 4.**

---

## Step 1 — Get this week's lab

From inside your `math170-yourname` folder:

```
git pull upstream main
```

The `lab14` folder appears, with two files: `lab14.ipynb` and
`lab14_card.py`. Your earlier work is untouched — Git only brings across what
is new.

**`git pull` says you are not in a repository?** You are in the wrong folder.
`cd` into `math170-yourname` first.

**`git pull` says "Need to specify how to reconcile divergent branches"?** Run
this once, then pull again:

```
git config --global pull.rebase false
git pull upstream main
```

If an editor opens asking for a merge message, save and close it.

---

## Step 2 — Work through the notebook

Open `lab14/lab14.ipynb` — in VS Code, or with `jupyter notebook` from inside
the `lab14` folder. Run the first code cell before anything else; it prints the
folder the notebook is working in, which must be `lab14`.

There are four tasks. In each one the `class` line, the `def` lines and the
docstrings are given — fill in the body of each method, and leave those lines
as they are. After you change a class, run its cell again, then its TEST cell.

A subclass keeps the base class it was made from: if you change `Card`
(Task 1) and run its cell again, run the `MinimumPayment`, `FixedPayment` and
`MinimumPlusExtra` cells again too, in that order.

The cell after Task 4 puts the family to work on \$3,000 owed at 24% a year,
and is already written for you: just run it.

---

## Step 3 — Build `lab14_card.py`

Near the end of the notebook there is a **build cell**: run it, and it collects
your four classes and writes them into `lab14_card.py` in this folder. Then
run the **check cell** after it.

**That file is what gets graded**, not the notebook. If you change an answer
later, fix it in the task cell and run the build cell again.

---

## Step 4 — Push it to your own repository

From inside `math170-yourname`:

```
git status
git add lab14/lab14_card.py
git commit -m "Complete Lab 14"
git push
```

`git status` will also list your notebook, `lab14.ipynb`, as modified. It stays
on your laptop. Stage the one file Gradescope needs, by name. **Avoid
`git add .`** — it sweeps in everything else sitting in the folder, and
anything you push is in your repository's history for good.

This goes to `origin`, your repository. (`upstream` is the course repository —
you pull from it, you never push to it.)

Refresh your repository on GitHub and check that `lab14/lab14_card.py` is
there with your code in it. Gradescope reads your repository, so if the file is
not on GitHub there is nothing to grade.

**Pushing is not submitting.**

---

## Step 5 — Submit on Gradescope

Open **gradescope.com directly in your browser** — **not through Canvas**, or
the GitHub connection will be refused.

**MATH 170 → Lab 14 → Submit**, then choose **GitHub**, your repository
`math170-yourname`, and the `main` branch.

Gradescope takes a **snapshot** at that moment. Push more work afterwards and you
must submit again — pushing alone changes nothing on Gradescope.

If GitHub will not connect, upload `lab14_card.py` directly instead. That
works just as well.

You may resubmit as many times as you like. The last one counts.

---

## Grading

This lab is graded on **completion**, not correctness.

- **Each of the four tasks is worth 25 points**, earned by doing real work on it.
  Your answer does not have to be right.
- A task left exactly as the starter wrote it — or a class whose name was
  changed — earns nothing for that task.
- A file that does not run, or no file at all, earns **0** overall.
- Gradescope shows which checks passed and which failed so you can see what to
  fix. Those checks do not change your score.

Attendance in lab is required in order to submit — sign the attendance sheet.

---

## If something breaks

- **A TEST cell says the class "was made from an older `Card`"** (or an older
  `MinimumPayment`) — you ran a base class's cell again after making its
  subclasses. Run the `Card`, `MinimumPayment`, `FixedPayment` and
  `MinimumPlusExtra` cells again, in that order, then the TEST cell.
- **`NotImplementedError: no rule in class ...`** — that is `Card`'s `payment`,
  working as it should: the class it names has no `payment` of its own. Is its
  `def payment` line still inside the class, indented? Or did `schedule` call
  `Card.payment` instead of the object's own, `self.payment(owed)`?
- **The TEST cell or the notebook never finishes** — `schedule` keeps going
  forever: it must stop when the balance is 0, or after 600 months. Interrupt
  the kernel (the square stop button), fix `schedule`, and run its cell again.
- **`RecursionError` in `MinimumPlusExtra`** — `self.payment(owed)` inside
  `payment` calls MinimumPlusExtra's own `payment` again, forever.
  MinimumPayment's is `super().payment(owed)`.
- **`AttributeError: ... has no attribute 'balance'`** (or `'apr'`) — the
  constructor did not hand those numbers to `Card`'s constructor. Call
  `super().__init__(balance, apr)`.
- **`NameError: name 'amount' is not defined`** (or `extra`) inside `payment` —
  those are attributes: `self.amount`, `self.extra`.
- **`TypeError: ... takes 2 positional arguments but 3 were given`** — a `def`
  line lost its `self`. Put the line back as it was given.
- **You fixed a class, but nothing changed** — run the class cell again. An
  object keeps the class it was made from, so make new objects after that.
- **The build cell says `partly done` or `unfinished`** — a method still has
  the line `# TODO: your code here`. Delete it, run that cell, then the build
  cell again.
- **The build cell says `MISSING ...`** — that class is not defined under its
  exact name. Put the `class` line back as it was given, run that cell, then run
  the build cell again.
- **`NameError` in the check cell, or on Gradescope** — a class uses something
  you made outside it in the notebook. The build cell copies the four classes
  only. Move it inside, run its cell, then the build cell again.
- **`ModuleNotFoundError: No module named 'lab14_card'`** — the notebook and
  `lab14_card.py` must be in the same folder, and you must run from inside
  `lab14`.
- **`git pull` stops with "Your local changes ... would be overwritten"** — a
  file you edited was also changed in the course repository. Ask me before doing
  anything else.
- **`Permission denied` when pushing** — you are pushing to the course
  repository. Run `git remote -v`; `origin` should be *your* repository.
- **Gradescope will not connect to GitHub** — you opened it through Canvas. Open
  gradescope.com directly.
