"""Unlock a graded quiz or graded lab the way a student does: open the lock pop-up and type the teacher's code.

The codes are secret and are not in this repository. Put them in tests/graded-codes.local.json
(ignored by git), as {"gq-w1-l1": "Q11-....", "gl-w1-l1": "L11-....", ...}.
Without that file, graded work stays locked and the tests that need it report "locked".
"""
import json, os

_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'graded-codes.local.json')
CODES = json.load(open(_PATH)) if os.path.exists(_PATH) else {}


def unlock(c, kind, lid):
    """kind 'q' (graded quiz) or 'l' (graded lab). Returns 'open', 'unlocked', or why it is still locked."""
    locked = c.js(f"!!document.querySelector('[data-act=gradedlocked][data-k={kind}][data-l=\"{lid}\"]')")
    if not locked:
        return 'open'
    code = CODES.get(f'g{kind}-{lid}')
    if not code:
        return 'locked (no code in tests/graded-codes.local.json)'
    c.js(f"document.querySelector('[data-act=gradedlocked][data-k={kind}][data-l=\"{lid}\"]').click(); 1")
    c.pump(0.3)
    c.js("(function(){var d=document.querySelector('#modal-root details'); if(d) d.open=true; "
         f"var i=document.querySelector('#modal-root .codeform input'); i.value={json.dumps(code)}; "
         "var f=document.querySelector('#modal-root .codeform'); f.requestSubmit ? f.requestSubmit() : f.dispatchEvent(new Event('submit',{bubbles:true,cancelable:true})); return 1})()")
    c.pump(2.5)
    still = c.js(f"!!document.querySelector('[data-act=gradedlocked][data-k={kind}][data-l=\"{lid}\"]')")
    return 'locked (code rejected)' if still else 'unlocked'
