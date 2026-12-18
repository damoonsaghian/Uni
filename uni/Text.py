# https://pygobject.gnome.org/tutorials/gtk4/textview.html
# https://gitlab.com/zulfian1732/jollpi-text-editor
# https://tree-sitter.github.io/tree-sitter/
# https://github.com/nextpad-plus-plus/nextpad-plus-plus-linux

# next and previous: word, line, paragraph

# "psi" followed by two succesive apostrophes will be replaced by "ψ"

# white space (space, tab, new line) + space -> tab

# elastic tabstops: "http://nickgravgaard.com/elastic-tabstops/"

# indentation guides:
# change the background color of leading tabs; interchange between 2 colors

# hanging indentation
# each line will be given a negative indent equal to (-0.5 - number'of'tabs'at'start) * size'of'tab'in'pixels
# https://api.pygobject.gnome.org/Gtk-4.0/class-TextTag.html#gi.repository.Gtk.TextTag.props.indent

# at the end of wrapped lines, draw an indicator
# https://docs.gtk.org/gtk4/struct.TextIter.html
# https://docs.gtk.org/gtk4/method.TextIter.forward_visible_line.html
# https://docs.gtk.org/gtk4/method.TextIter.starts_line.html
# https://docs.gtk.org/gtk4/vfunc.TextView.snapshot_layer.html

# clipboard handling for text, image, and "text/uri-list"
# for the latter, hard'link the files into the ".data" directory, ask for a name, and insert the path

# url links can have two parts: gnunet, web

# search and dictionary

# UPM URL (gnunet://fs/sks/$namespace/packages/$package_name): spm install <url>

# show/hide a floating Terminal window for a command line/block (starting with ;)

# ;jin ;py ;qal
# notebook interface for Jina, Pyhton and Qalculate, which can be used as calculator, unit conversion, etc
# https://github.com/heidefinnischen/cuneo
# https://qalculate.github.io/

# schedules:
# show notifications beforehand
# weather forcast
# https://python-weather.readthedocs.io/en/latest/
# https://gnome.pages.gitlab.gnome.org/libgweather/

# exchange rates and currency data
# https://frankfurter.dev/

# text to speach
