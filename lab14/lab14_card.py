"""
MATH 170 - Lab 14: Paying Off a Credit Card
Fall 2026

This is the file that gets graded.

1. Work through lab14.ipynb and get each class working there.
2. Run the build cell near the end of the notebook. It collects your four
   classes and rewrites this file for you.
3. Run the check cell after it.
4. Commit, push to your own repository, and submit on Gradescope.

Changed your mind about an answer? Fix it in the notebook and run the build
cell again -- this file is rewritten from scratch each time.
"""

class Card:
    """A credit card balance, paid off month by month. Each subclass has its own rule for the payment."""

    def __init__(self, balance, apr):
        """balance: dollars owed today.   apr: yearly interest rate (0.24 is 24% a year)."""
        self.balance, self.apr = balance, apr

    def payment(self, owed):
        """
        The dollars paid this month, when owed dollars are owed (the month's
        interest already added). Card has no rule of its own: every subclass
        must define one. Here, raise NotImplementedError, with a message that
        names the class of the object.
        """
        # TODO: your code here
        return None

    def schedule(self):
        """
        The list of balances, month by month: balance first, then the balance
        after each month's payment, ending with the 0 of the month the card is
        paid off. Each month: owed = B + B*apr/12, then pay self.payment(owed),
        but never more than owed. Stop after 600 months, even if the balance is
        not 0 yet.

        Example: $500 owed, and a subclass whose payment is always $200.
            apr = 0      ->  [500, 300, 100, 0]     the last payment is only $100
            apr = 0.12   ->  [500, 305, 108.05, 0]  owed: 505, then 308.05, then 109.13
        """
        # TODO: your code here
        return None


class MinimumPayment(Card):
    """Paying the minimum the card asks for every month."""

    def payment(self, owed):
        """The minimum payment: 3% of owed, but never less than 25 dollars."""
        # TODO: your code here
        return None


class FixedPayment(Card):
    """Paying the same amount every month."""

    def __init__(self, balance, apr, amount):
        """
        Card's constructor stores balance and apr: call it with super().
        Then store amount, the dollars paid every month, as self.amount.
        """
        # TODO: your code here
        return None

    def payment(self, owed):
        """The payment: amount, whatever is owed (schedule never pays more than owed)."""
        # TODO: your code here
        return None


class MinimumPlusExtra(MinimumPayment):
    """Paying the minimum the card asks for, plus extra dollars every month."""

    def __init__(self, balance, apr, extra):
        """
        Card's constructor stores balance and apr: call it with super().
        Then store extra, the dollars paid on top of the minimum, as self.extra.
        """
        # TODO: your code here
        return None

    def payment(self, owed):
        """The minimum payment, from super().payment(owed), plus extra."""
        # TODO: your code here
        return None
