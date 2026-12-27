# Rules: orders

## R-ORDERS-1. An order is never charged twice

> "If the payment page is opened twice, they pay once."
> Questions file, Q4, a made-up date.

**The rule.** A second press of Pay on the same order does nothing.

**Guarded by.** `tests/test_orders.py::test_pay_twice`, run on every commit; the owner's review at each release.

## R-ORDERS-2. A cancelled order can be brought back for a day

> "Let them undo a cancel until the next morning."
> Questions file, Q9, a made-up date.

**The rule.** A cancelled order shows "Undo" until 9 the next morning.

**Guarded by.** None yet.

## R-ORDERS-3. Prices show with tax

**Guarded by.** [The tests or checks that name this rule.]
