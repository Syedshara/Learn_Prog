import wx

class MyFrame(wx.Frame):
    def __init__(self):
        super().__init__(None, title="Proportion Demo", size=(300, 300))
        panel = wx.Panel(self)

        # A FlexGridSizer with 3 rows and 1 column
        fgs = wx.FlexGridSizer(3, 1, 10, 10)

        # --- Create the widgets ---
        label = wx.StaticText(panel, label="This row does not grow.")
        text_ctrl_1 = wx.TextCtrl(panel, style=wx.TE_MULTILINE, 
                                  value="I have a growth proportion of 2.")
        text_ctrl_2 = wx.TextCtrl(panel, style=wx.TE_MULTILINE, 
                                  value="I have a growth proportion of 3, so I grow faster.")

        # --- Set the Growable Proportions ---
        # Make the second row (index 1) growable with a weight of 2
        fgs.AddGrowableRow(1, 2)

        # Make the third row (index 2) growable with a weight of 3
        fgs.AddGrowableRow(2, 3)

        # Also make the column growable so the widgets can expand horizontally
        fgs.AddGrowableCol(0, 1)

        # Add widgets to the sizer, making them expand to fill their space
        fgs.Add(label, 0, wx.EXPAND)
        fgs.Add(text_ctrl_1, 0, wx.EXPAND)
        fgs.Add(text_ctrl_2, 0, wx.EXPAND)

        panel.SetSizer(fgs)
        self.Centre()

# --- Run the application ---
app = wx.App()
frame = MyFrame()
frame.Show()
app.MainLoop()