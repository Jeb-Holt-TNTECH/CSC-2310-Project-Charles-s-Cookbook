import curses, time, textwrap

recipes = ["Grilled Cheese", "Chicken Alfredo", "Beef Nachos"]
recipes_dict = {"Grilled Cheese" : 1, "Chicken Alfredo" : 2, "Beef Nachos" : 3}



# +---------------------------------------------------------------------------+
# |   Function: main                                                         |
# |   Current Functionality:                                                 |
# |       Draws the experimental curses layout and waits for keyboard        |
# |       input.                                                             |
# +---------------------------------------------------------------------------+
def main(stdscr):
    # Hide cursor
    curses.curs_set(0)

    # Allow arrow keys, function keys, etc.
    stdscr.keypad(True)
    stdscr.nodelay(True)
    count = 0
    display_result = 0
    timer = 0

    while True:
        timer += 1
        stdscr.erase()

        # Current terminal dimensions
        height, width = stdscr.getmaxyx()

        # Layout sizes
        header_height = 3
        footer_height = 3

        content_top = header_height
        content_bottom = height - footer_height

        # Divider at 40% of screen width
        divider = int(width * 0.3)

        # -----------------------------
        # OUTER BORDER
        # -----------------------------

        stdscr.border()

        # -----------------------------
        # HORIZONTAL DIVIDERS
        # -----------------------------

        # Bottom of header
        stdscr.hline(
            header_height - 1,
            1,
            curses.ACS_HLINE,
            width - 2
        )

        # Top of footer
        stdscr.hline(
            content_bottom,
            1,
            curses.ACS_HLINE,
            width - 2
        )

        # -----------------------------
        # VERTICAL DIVIDER
        # -----------------------------

        stdscr.vline(
            content_top,
            divider,
            curses.ACS_VLINE,
            content_bottom - content_top
        )

        # -----------------------------
        # CONNECT DIVIDERS
        # -----------------------------

        stdscr.addch(
            header_height - 1,
            divider,
            curses.ACS_TTEE
        )

        stdscr.addch(
            content_bottom,
            divider,
            curses.ACS_BTEE
        )

        # -----------------------------
        # TEXT
        # -----------------------------

        title = "Ch" + str(timer) + "rles's Recipe Book"

        stdscr.addstr(
            1,
            (width - len(title)) // 2,
            title
        )

        stdscr.addstr(
            content_top + 1,
            2,
            "Recipes"
        )
        list_len = 0
        for i in range(len(recipes)):
            list_len += 1
            if count < 0:
                count = 0
            if count > len(recipes) - 1:
                count = len(recipes) - 1
            if count == i:
                stdscr.addstr(
                    content_top + 1 + list_len,
                    2,
                    ">" + recipes[i]
                )
            else:
                stdscr.addstr(
                    content_top + 1 + list_len,
                    2,
                    recipes[i]
                )
        stdscr.addstr(
            content_top + 1,
            divider + 2,
            "Recipe Information"
        )
        if display_result == 1:
            stdscr.addstr(
                content_top + 2,
                divider + 2,
                "Hi",
            )

        controls = "[Enter] Select    [Q] Quit"

        if timer % 50 != 0:
            stdscr.addstr(
                height - 2,
                2,
                controls,
            )

        # Actually draw everything
        stdscr.refresh()

        # Wait for keyboard input
        key = stdscr.getch()

        if key in (ord("q"), ord("Q")):
            break
        elif key == curses.KEY_UP:
            count -= 1
        elif key == curses.KEY_DOWN:
            count += 1
        elif key == curses.KEY_RIGHT:
            display_result = 1
        elif key == curses.KEY_LEFT:
            display_result = 0
        time.sleep(0.05)


if __name__ == "__main__":
    curses.wrapper(main)