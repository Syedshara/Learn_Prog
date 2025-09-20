import wx

# It's good practice to use unique IDs for menu and toolbar items.
# This helps wxPython distinguish between them when an event occurs.
ID_INFO = wx.NewIdRef()
ID_EXIT = wx.NewIdRef()

class MyFrame(wx.Frame):
    def __init__(self):
        # Initialize the parent Frame
        super().__init__(None, title="App with Menu, Toolbar & Dialog", size=(600, 400))

        # --- Step 1: Create the Menu Bar ---
        menu_bar = wx.MenuBar()
        
        # Create the 'File' menu
        file_menu = wx.Menu()
        
        # Add an 'Info' item to the 'File' menu.
        # The text after '&' is the keyboard shortcut (e.g., Alt+I).
        info_item = file_menu.Append(ID_INFO, "&Info", "Show information about this app")
        
        # Add a separator line
        file_menu.AppendSeparator()
        
        # Add an 'Exit' item
        exit_item = file_menu.Append(ID_EXIT, "E&xit", "Close the application")

        # Add the 'File' menu to the main menu bar
        menu_bar.Append(file_menu, "&File")
        
        # Attach the menu bar to the frame
        self.SetMenuBar(menu_bar)

        # --- Step 2: Create the Toolbar ---
        # The CreateToolBar() method is a convenient way to add a simple toolbar.
        toolbar = self.CreateToolBar()
        
        # Add a tool to the toolbar. It will use the same ID as the Exit menu item.
        # wx.ArtProvider helps get standard, cross-platform icons.
        toolbar.AddTool(ID_EXIT, "Exit", wx.ArtProvider.GetBitmap(wx.ART_QUIT))
        
        # Finalize the toolbar's layout. This is a required step.
        toolbar.Realize()

        # --- Step 3: Create other widgets (like a text area) ---
        # A simple text control to make the window look like an editor.
        self.text_area = wx.TextCtrl(self, style=wx.TE_MULTILINE)

        # --- Step 4: Bind Events to Handlers ---
        # When the menu item with ID_INFO is selected, call self.OnInfo
        self.Bind(wx.EVT_MENU, self.OnInfo, id=ID_INFO)
        
        # When the menu item OR toolbar tool with ID_EXIT is selected, call self.OnExit
        self.Bind(wx.EVT_MENU, self.OnExit, id=ID_EXIT)

        self.Centre()
        self.Show()

    # --- Step 5: Define the Event Handlers ---
    def OnInfo(self, event):
        """
        This handler is called for the 'Info' menu item.
        It creates and shows a modal MessageDialog.
        """
        wx.MessageBox(
            "This is a simple application to demonstrate Menus, Toolbars, and Dialogs.",
            "About This Application",
            style=wx.OK | wx.ICON_INFORMATION,
            parent=self
        )

    def OnExit(self, event):
        """
        This handler is called for both the 'Exit' menu item and the toolbar button.
        It closes the frame, which terminates the application.
        """
        self.Close()

# --- Standard Application Boilerplate ---
if __name__ == '__main__':
    app = wx.App()
    frame = MyFrame()
    app.MainLoop()