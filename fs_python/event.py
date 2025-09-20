import wx

class MyFrame(wx.Frame):
    def __init__(self):
        super().__init__(None, title="Advanced Event Demo", size=(400, 250))
        panel = wx.Panel(self)
        vbox = wx.BoxSizer(wx.VERTICAL)

        # --- 1. Widget for Hover Events ---
        self.hover_label = wx.StaticText(panel, label="Hover over me!")
        self.hover_label.SetFont(wx.Font(14, wx.DEFAULT, wx.NORMAL, wx.BOLD))
        
        # --- 2. Widget for Text and Key Events ---
        self.text_input = wx.TextCtrl(panel, style=wx.TE_PROCESS_ENTER)
        
        # --- 3. A Status Label to show which event is firing ---
        self.status_label = wx.StaticText(panel, label="Status: Waiting for an event...")
        
        # Add widgets to sizer
        vbox.Add(self.hover_label, proportion=1, flag=wx.ALIGN_CENTER_HORIZONTAL | wx.ALL, border=20)
        vbox.Add(wx.StaticText(panel, label="Type in the box below:"), 0, wx.LEFT, 20)
        vbox.Add(self.text_input, proportion=0, flag=wx.EXPAND | wx.ALL, border=20)
        vbox.Add(self.status_label, proportion=1, flag=wx.ALIGN_CENTER_HORIZONTAL | wx.ALL, border=10)
        
        panel.SetSizer(vbox)

        # --- Binding the Events ---
        # Bind hover events to the top label
        self.hover_label.Bind(wx.EVT_ENTER_WINDOW, self.OnMouseEnter)
        self.hover_label.Bind(wx.EVT_LEAVE_WINDOW, self.OnMouseLeave)
        
        # Bind text and key events to the input box
        self.text_input.Bind(wx.EVT_TEXT, self.OnTextChange)
        self.text_input.Bind(wx.EVT_KEY_DOWN, self.OnKeyPress)

        self.Centre()
        self.Show()

    # --- Event Handlers ---
    def OnMouseEnter(self, event):
        """Handler for mouse hover entry."""
        self.status_label.SetLabel("Event: Mouse Entered 'Hover over me!'")
        self.hover_label.SetForegroundColour((0, 128, 0)) # Dark Green
        self.Refresh()

    def OnMouseLeave(self, event):
        """Handler for mouse hover exit."""
        self.status_label.SetLabel("Event: Mouse Left the label")
        self.hover_label.SetForegroundColour(wx.BLACK)
        self.Refresh()
        
    def OnTextChange(self, event):
        """Handler for text changes in the TextCtrl."""
        current_text = event.GetString()
        self.status_label.SetLabel(f"Event: Text changed to '{current_text}'")
        
    def OnKeyPress(self, event):
        """Handler for key presses."""
        key_code = event.GetKeyCode()
        self.status_label.SetLabel(f"Event: Key pressed with code: {key_code}")
        # Let the event continue so the character still appears in the box
        event.Skip()

# --- Application Boilerplate ---
app = wx.App()
frame = MyFrame()
app.MainLoop()