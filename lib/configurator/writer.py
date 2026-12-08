# writer
# write a configuration file according to passed values and items

from tomlkit import document, comment, item, aot
from time import strftime

from ..utility import is_private_item_name
from ..i18n.strings import UI_APP

# the comment text constants for the configuration file are defined here
COMMENT_PUBLIC_SECTION = "global parameters and user defined items"
COMMENT_PRIVATE_ITEMS = "private items: please do not modify below this line"


# these two (horrible) hacks will help clean up the resulting document
# just keep double empty lines when found
def _strip_extra_newlines(s: str) -> str:
    while s.find("\n\n\n\n") >= 0:
        s = s.replace("\n\n\n\n", "\n\n\n")
    return s

# only keep the last instance of the private comment
def _strip_extra_priv_comments(s: str) -> str:
    cmt = comment(COMMENT_PRIVATE_ITEMS).as_string().rstrip()
    li = reversed(s.split("\n"))
    lres = []
    found = False
    for x in li:
        if x == cmt:
            if not found:
                found = True
                lres.append(cmt)
            else:
                pass
        else:
            lres.append(x)
    return "\n".join(reversed(lres))


# all items have an `as_table()` utility that converts them to TOML tables
# this writer separates private items from user created ones
def write_whenever_config(filename, tasks, conditions, events, globals):
    head = document()
    doc = document()
    priv = document()
    mod_time = strftime("%Y-%m-%d @%H:%M:%S")
    head.add(comment(f"{UI_APP}: {mod_time}"))
    head.add(comment(COMMENT_PUBLIC_SECTION))
    for k in globals:
        if globals[k] is not None:
            doc.add(k, item(globals[k]))
    priv.add(comment(COMMENT_PRIVATE_ITEMS))
    p = aot()
    t = aot()
    for elem in tasks:
        if is_private_item_name(elem.name):
            p.append(elem.as_table())
        else:
            t.append(elem.as_table())
    doc.append("task", t)
    priv.append("task", p)
    p = aot()
    t = aot()
    for elem in conditions:
        if is_private_item_name(elem.name):
            p.append(elem.as_table())
        else:
            t.append(elem.as_table())
    doc.append("condition", t)
    priv.append("condition", p)
    p = aot()
    t = aot()
    for elem in events:
        if is_private_item_name(elem.name):
            p.append(elem.as_table())
        else:
            t.append(elem.as_table())
    doc.append("event", t)
    priv.append("event", p)
    contents = _strip_extra_newlines(
        _strip_extra_priv_comments(
            "\n".join([head.as_string(), doc.as_string(), priv.as_string()])
        )
    )
    with open(filename, "w") as f:
        f.write(contents)


# end.
