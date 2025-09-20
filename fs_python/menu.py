import wx

# Use a unique ID for the "About" and "Quit" events
ID_ABOUT = wx.NewIdRef()
ID_QUIT = wx.NewIdRef()

class MyFrame(wx.Frame):
    def __init__(self):
        super().__init__(None, title="Menus, Toolbars & Dialogs Demo", size=(400, 300))

        # --- 1. Create the Menu Bar --- [cite: 1226]
        menu_bar = wx.MenuBar()
        
        # Create a "File" menu
        file_menu = wx.Menu()
        
        # Add an "About" item to the File menu
        file_menu.Append(ID_ABOUT, "&About", "Information about this program")
        file_menu.AppendSeparator() # Adds a dividing line [cite: 1240]
        # Add a "Quit" item
        file_menu.Append(ID_QUIT, "E&xit", "Terminate the program")
        
        # Add the File menu to the menu bar
        menu_bar.Append(file_menu, "&File")
        
        # Attach the menu bar to the frame
        self.SetMenuBar(menu_bar)

        # --- 2. Create the Toolbar --- [cite: 1370]
        toolbar = self.CreateToolBar()
        # You would typically use a wx.Bitmap for the icon, e.g., wx.Bitmap('quit.png')
        # For simplicity, we'll use a built-in stock bitmap.
        quit_tool = toolbar.AddTool(ID_QUIT, "Quit", wx.ArtProvider.GetBitmap(wx.ART_QUIT))
        toolbar.Realize() # Finalizes the toolbar layout

        # --- 3. Bind Events to Handlers ---
        self.Bind(wx.EVT_MENU, self.OnAbout, id=ID_ABOUT)
        self.Bind(wx.EVT_MENU, self.OnQuit, id=ID_QUIT)
        # Note: The toolbar button with ID_QUIT also generates a wx.EVT_MENU event

        self.Centre()
        self.Show(True)

    def OnAbout(self, event):
        """
        Displays a modal MessageDialog. The main window cannot be used
        until this dialog is closed.
        """
        about_info = wx.MessageDialog(
            self, 
            "This is a demo application for wxPython.",
            "About This App",
            wx.OK | wx.ICON_INFORMATION
        )
        about_info.ShowModal() # Show as a modal dialog [cite: 2047]
        about_info.Destroy()

    def OnQuit(self, event):
        """Closes the frame, terminating the application."""
        self.Close()

# --- Application Boilerplate ---
app = wx.App()
frame = MyFrame()
app.MainLoop()