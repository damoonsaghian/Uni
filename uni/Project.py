# if there is a saved session file for the project, restore it

# ".cache/uni/notif-*" files: notifications

# https://gitlab.gnome.org/GNOME/libpanel

# for a new project create "$project_dir/.meta/gnunet" file containing these lines:
# , project name
# , the level of anonymity
# , gnunet namespaces (public key of the egos that can publish the project)
#
# an ego (key pair) for each project group
# when creating a project group, offer the user to create a new ego, or reuse the ego of other groups
#
# implement the user interface to add or remove egos from "$project_dir/.meta/gnunet"

# https://docs.gnunet.org/latest/users/gns.html#revocation
# https://docs.gnunet.org/latest/developers/apis/revocation.html
# the revoke message will be pre'calculated (can take days or weeks)

hash2path():

path2hash():
	# for any file in wdir, newer than the hash file (in pristine), calculate its hash,
	# copy (reflink) it to its hash'named path
	# for any entry in the hash file, if the file exists in wdir, copy it too

class Project:
	pull(gnNamespace):
		# cp --rflink=auto "${project_dir}"/* "${project_dir}"/.cache/ushare/pull/
		# show a three'way diff, based on the main branch, pristine, and the working directory
		# then the user will be asked to accept all or some parts of the diff
	
	pull_Request():
		# first publish the pristine and the working directory (except .cache)
		# then send the two addresses to the main developer
	
	pull_request_retrieve(pristine_uri, wdir_uri):
		# send a message to the main developer
		# unpublish the two links (printine and the working directory)
	
	pull_request_answer(pristine_uri, branch_uri):
		# this will be run by the main developer
		# make a diff based on the sent pristine and branch, plus our own working directory	
		
		# pull requests can be kept to trace backdoors found later, back to the origin author
	
	publish(gn_namespace, project_name):
		# for any file in wdir, newer than the hash file (in pristine), calculate its hash, copy it to its hash'named path
		# for any entry in the hash file, if the file exists in wdir, copy it too
		# gnunet publish
	
	publish_package():

class ProjectView:
	dir: String
	widget: Overlay # floating layer can be used to view web'pages, images and videos
	mainView: ListBox
	files: Files
	centerView: Stack
	
	new(dirPath):
		self.dirPath = dirPath
		self.widget: Overlay = Overlay()
		mainBox = Box(orient: HORIZONTAL)
		widget.setChild(mainBox)
		
		self.files = Files()
		mainBox.append(files)
		
		self.centerView = Stack()
		mainBox.append(centerView)
		# dim unfocused center view
