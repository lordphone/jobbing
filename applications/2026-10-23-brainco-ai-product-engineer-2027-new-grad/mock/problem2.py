"""
Problem 2: Case notes store with undo

Caseworkers edit a case record field by field. Build an in-memory store that
supports:

    set(key, value)
    get(key)          -> value, or None if not set
    delete(key)
    begin()           -> start a transaction
    rollback()        -> undo everything since the most recent begin()
    commit()          -> make all open transactions permanent

Transactions can be nested.

Example:
    s = Store()
    s.set("status", "open")
    s.begin()
    s.set("status", "approved")
    s.get("status")      # "approved"
    s.rollback()
    s.get("status")      # "open"
"""

# Questions:
#
# Plan:
#


_MISSING = object()  # marks "this key didn't exist before the transaction"


class Store:
    def __init__(self):
        self.data = {}          # live values
        self.undo_stack = []    # one dict per open begin(): {key: value_before_this_tx}

    def _remember(self, key):
        """Save the key's original value, only the first time it changes in this transaction."""
        if self.undo_stack and key not in self.undo_stack[-1]:
            self.undo_stack[-1][key] = self.data.get(key, _MISSING)

    def begin(self):
        self.undo_stack.append({})

    def set(self, key, value):
        self._remember(key)
        self.data[key] = value

    def get(self, key):
        return self.data.get(key)

    def delete(self, key):
        if key not in self.data:
            return
        self._remember(key)
        del self.data[key]

    def rollback(self):
        if not self.undo_stack:
            raise RuntimeError("no transaction to roll back")
        for key, old in self.undo_stack.pop().items():
            if old is _MISSING:
                self.data.pop(key, None)
            else:
                self.data[key] = old

    def commit(self):
        if not self.undo_stack:
            raise RuntimeError("no transaction to commit")
        self.undo_stack.clear()


if __name__ == "__main__":
    s = Store()
    s.set("status", "open")
    s.begin()
    s.set("status", "approved")
    assert s.get("status") == "approved"
    s.rollback()
    assert s.get("status") == "open"
    print("example passed")

    # nested: each rollback undoes only the innermost begin
    s.begin(); s.set("status", "review")
    s.begin(); s.set("status", "approved"); s.set("status", "closed")
    s.rollback()
    assert s.get("status") == "review"
    s.rollback()
    assert s.get("status") == "open"

    # a key created inside a transaction disappears on rollback
    s.begin(); s.set("note", "call member"); s.rollback()
    assert s.get("note") is None and "note" not in s.data

    # delete inside a transaction comes back on rollback
    s.begin(); s.delete("status"); assert s.get("status") is None; s.rollback()
    assert s.get("status") == "open"

    # commit makes everything permanent
    s.begin(); s.set("status", "approved"); s.begin(); s.set("owner", "leo"); s.commit()
    assert s.get("status") == "approved" and s.get("owner") == "leo"

    # errors when nothing is open
    for op in (s.rollback, s.commit):
        try:
            op(); assert False
        except RuntimeError:
            pass
    print("all tests passed")
