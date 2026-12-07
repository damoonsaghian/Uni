from gi.repository import Gio as gio
from gi.repository import Gtk as gtk
from gi.repository import Adw as adw

from ..uni.menu import Menu

current_app = "uni.Uni"
previous_app = "uni.Uni"

def swapp(app_id :str):
	global current_app, previous_app
	
	swaywrap_script = f'''
		swaymsg workspace "{app_id}";
		swaymsg [con_id=__focused__] focus ||
		f'bwrap --bind / / --bind /dev/null ~/.local/share/applications -- gtk4-launch "{app_id}"
	'''
	# note that this script only runs apps in /usr/share/applications or /usr/local/share/applications
	# to run apps not installed by root user, create a sandboxed desktop file and put it in /usr/local/share/applications
	# this is what upm does
	
	gio.Subprocess(argv=['sh', '-c', swaywrap_script])
	previous_app = current_app
	current_app = app_id

def swapp_view(naview :adw.NavigationView) -> gtk.Widget:
	menu = Menu()
	# model is made from prompt, system, and application's desktop files
	# the factory produces items that when activated:
	# , for prompt and system: naview.push_by_tag('prompt')
	# , for apps call swapp(app_id)
	
	# context buttons:
	# close button (shortcut: delete)
	# autostart button: put an empty file named $app_id.desktop in ~/.config/autostart
	return adw.Clamp(
		child=menu,
		orientation=gtk.Orientation.HORIZONTAL,
		maximum_size=960,
		unit=adw.LengthUnit.SP
	)

def setup_swapp(ushell :gtk.Application):
	ushell.get_dbus_connection().signal_subscribe(
		None, "ushell.Ushell", "SwappPrevious", "/ushell/Ushell", None, gio.DBusSignalFlags.NONE,
		lambda: gio.Subprocess(argv=['swaymsg', f'workspace {previous_app}'])
	)
	
	autostart_script='''
		gio list ~/.config/autostart | while read file_name; do
			app_id="$(echo "${file_name%.desktop}")"
			swaymsg workspace "$app_id"
			swaymsg [con_id=__focused__] focus ||
			bwrap --bind / / --bind /dev/null ~/.local/share/applications -- gtk4-launch "{app_id}"
		done
	'''
	gio.Subprocess(argv=['sh', '-c', autostart_script])
	
	swapp('uni.Uni')
