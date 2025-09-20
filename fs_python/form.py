import wx

class MyFormFrame(wx.Frame):
    def __init__(self):
        super().__init__(None, title="Form with CheckBox & RadioBox", size=(400, 350))
        
        panel = wx.Panel(self)
        
        # --- Create a vertical sizer for the main layout ---
        main_sizer = wx.BoxSizer(wx.VERTICAL)

        # --- 1. Create a CheckBox ---
        # A StaticBox provides a nice border and label for a group of controls.
        checkbox_group = wx.StaticBox(panel, label="Notifications")
        checkbox_sizer = wx.StaticBoxSizer(checkbox_group, wx.VERTICAL)
        
        self.cb_email = wx.CheckBox(panel, label="Receive email notifications")
        self.cb_sms = wx.CheckBox(panel, label="Receive SMS notifications")
        self.cb_email.SetValue(True) # Set a default value

        # Add checkboxes to their sizer
        checkbox_sizer.Add(self.cb_email)
        checkbox_sizer.Add(self.cb_sms)
        
        # --- 2. Create a RadioBox ---
        # wx.RadioBox is a convenient way to manage a group of radio buttons.
        choices = ["Beginner", "Intermediate", "Advanced"]
        self.rb_level = wx.RadioBox(panel, label="Select Your Skill Level", choices=choices, 
                                    majorDimension=1, style=wx.RA_SPECIFY_COLS)

        # --- 3. Create OK and Cancel Buttons ---
        ok_button = wx.Button(panel, label="OK")
        cancel_button = wx.Button(panel, label="Cancel")
        
        # Use a horizontal sizer to place buttons side-by-side
        button_sizer = wx.BoxSizer(wx.HORIZONTAL)
        button_sizer.Add(ok_button, 0, wx.ALL, 5)
        button_sizer.Add(cancel_button, 0, wx.ALL, 5)

        # --- 4. Add all elements to the main sizer ---
        main_sizer.Add(checkbox_sizer, 0, wx.EXPAND | wx.ALL, 10)
        main_sizer.Add(self.rb_level, 0, wx.EXPAND | wx.ALL, 10)
        main_sizer.Add(button_sizer, 0, wx.ALIGN_CENTER | wx.TOP | wx.BOTTOM, 10)

        panel.SetSizer(main_sizer)

        # --- 5. Bind the button events ---
        ok_button.Bind(wx.EVT_BUTTON, self.OnOK)
        cancel_button.Bind(wx.EVT_BUTTON, self.OnCancel)

        self.Centre()
        self.Show()

    # --- 6. Define Event Handlers ---
    def OnOK(self, event):
        """
        Handler for the OK button. It gathers the data from the form
        and displays it in a success dialog.
        """
        # Get the state of the checkboxes
        email_checked = self.cb_email.IsChecked()
        sms_checked = self.cb_sms.IsChecked()
        
        # Get the selected radio button label
        level_selected = self.rb_level.GetStringSelection()
        
        # Format the message
        message = (
            f"Preferences Saved Successfully!\n\n"
            f"Skill Level: {level_selected}\n"
            f"Email Notifications: {'Yes' if email_checked else 'No'}\n"
            f"SMS Notifications: {'Yes' if sms_checked else 'No'}"
        )
        
        # Show the modal success dialog
        wx.MessageBox(message, "Success")

    def OnCancel(self, event):
        """Handler for the Cancel button."""
        self.Close()


# --- Application Boilerplate ---
if __name__ == '__main__':
    app = wx.App()
    frame = MyFormFrame()
    app.MainLoop()