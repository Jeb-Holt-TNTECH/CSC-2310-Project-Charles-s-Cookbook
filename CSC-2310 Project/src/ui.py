"""Reusable terminal presentation functions."""
import curses
import textwrap


# +---------------------------------------------------------------------------+
# |   Function: put                                                          |
# |   Current Functionality:                                                 |
# |       Writes text within the available terminal boundaries.              |
# +---------------------------------------------------------------------------+
def put(screen, y, x, text, attr=0):
    h, w = screen.getmaxyx()
    if 0 <= y < h and 0 <= x < w - 1:
        screen.addnstr(y, x, str(text), w-x-1, attr)


# +---------------------------------------------------------------------------+
# |   Function: frame                                                        |
# |   Current Functionality:                                                 |
# |       Checks terminal size and draws the title, divider and navigation   |
# |       footer.                                                            |
# +---------------------------------------------------------------------------+
def frame(screen, title, footer):
    while True:
        screen.erase()
        h, w = screen.getmaxyx()
        if h >= 8 and w >= 30:
            break
        put(screen, 0, 0, 'Enlarge terminal (30 x 8)')
        screen.refresh()
        screen.getch()
    put(screen, 1, 2, title, curses.A_BOLD)
    put(screen, 2, 2, '-'*(w-4))
    put(screen, h-2, 2, footer)
    return h, w


# +---------------------------------------------------------------------------+
# |   Function: display_menu                                                 |
# |   Current Functionality:                                                 |
# |       Displays selectable options and returns an index or None on        |
# |       Escape.                                                            |
# +---------------------------------------------------------------------------+
def display_menu(stdscr, title, options):
    """Return selected index, or None on Escape."""
    if not options:
        return None
    selected = 0
    while True:
        h, w = frame(stdscr, title, 'Arrows: move | Enter: select | Esc: back')
        rows = h-5
        offset = max(0, selected-rows+1)
        for i in range(offset, min(len(options), offset+rows)):
            put(stdscr, 3+i-offset, 2, options[i], curses.A_REVERSE if i == selected else 0)
        stdscr.refresh()
        key = stdscr.getch()
        if key == curses.KEY_UP:
            selected = (selected-1) % len(options)
        elif key == curses.KEY_DOWN:
            selected = (selected+1) % len(options)
        elif key in (10, 13, curses.KEY_ENTER):
            return selected
        elif key == 27:
            return None


# +---------------------------------------------------------------------------+
# |   Function: display_list                                                 |
# |   Current Functionality:                                                 |
# |       Wraps and displays information with vertical scrolling.            |
# +---------------------------------------------------------------------------+
def display_list(stdscr, title, items):
    items = list(items) or ['No items to display.']
    offset = 0
    while True:
        h, w = frame(stdscr, title, 'Arrows: scroll | Enter/Esc: back')
        lines = [line for item in items for part in str(item).split('\n') for line in (textwrap.wrap(part, w-5) or [''])]
        rows = h-5
        limit = max(0, len(lines)-rows)
        offset = min(offset, limit)
        for i, line in enumerate(lines[offset:offset+rows]):
            put(stdscr, 3+i, 2, line)
        stdscr.refresh()
        key = stdscr.getch()
        if key == curses.KEY_UP:
            offset = max(0, offset-1)
        elif key == curses.KEY_DOWN:
            offset = min(limit, offset+1)
        elif key in (27, 10, 13, curses.KEY_ENTER):
            return


# +---------------------------------------------------------------------------+
# |   Class: Cancelled                                                       |
# |   Current Functionality:                                                 |
# |       Signals that the user cancelled the current operation.             |
# +---------------------------------------------------------------------------+
class Cancelled(Exception):
    pass


# +---------------------------------------------------------------------------+
# |   Function: get_input                                                    |
# |   Current Functionality:                                                 |
# |       Collects text with keyboard editing and Escape cancellation.       |
# +---------------------------------------------------------------------------+
def get_input(stdscr, prompt):
    """Read text; Escape cancels the current operation."""
    value = ''
    try:
        curses.curs_set(1)
    except curses.error:
        pass
    try:
        while True:
            h, w = frame(stdscr, 'Enter information', 'Enter: accept | Esc: cancel')
            put(stdscr, 3, 2, prompt)
            visible = value[-(w-5):]
            put(stdscr, 4, 2, visible)
            stdscr.move(4, 2+len(visible))
            stdscr.refresh()
            key = stdscr.get_wch()
            if key in ('\n', '\r', curses.KEY_ENTER):
                return value.strip()
            if key == '\x1b':
                raise Cancelled()
            if key in ('\b', '\x7f', curses.KEY_BACKSPACE):
                value = value[:-1]
            elif isinstance(key, str) and key.isprintable():
                value += key
    finally:
        try:
            curses.curs_set(0)
        except curses.error:
            pass


# +---------------------------------------------------------------------------+
# |   Function: show_message                                                 |
# |   Current Functionality:                                                 |
# |       Displays a message until the user returns.                         |
# +---------------------------------------------------------------------------+
def show_message(stdscr, message):
    display_list(stdscr, 'Message', [message])
