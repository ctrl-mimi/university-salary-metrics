import wx
import wx.xrc
from db_config import get_connection

dbl_connection = get_connection()

if dbl_connection.is_connected():
    print("Database Connected")

cur = dbl_connection.cursor()


class MyFrame(wx.Frame):
    def __init__(self, parent, staff_id, first_name, last_name,hours_worked, dependent, hourly_rate, basic_salary):
        wx.Frame.__init__(self, parent, id=wx.ID_ANY, title="Senior NASU's Salary Checker", pos=wx.DefaultPosition,
                          size=wx.Size(400, 550), style=wx.DEFAULT_FRAME_STYLE | wx.TAB_TRAVERSAL)
        self.textCtrl8 = staff_id
        self.textCtrl6 = first_name
        self.textCtrl7 = last_name
        self.text_ctrl2 = hours_worked
        self.text_ctrl3 = dependent
        self.text_ctrl4 = hourly_rate
        self.text_ctrl5 = basic_salary

        self.SetSizeHints(wx.DefaultSize, wx.DefaultSize)
        # Create scrollable window
        self.scroll = wx.ScrolledWindow(
            self, wx.ID_ANY,
            wx.DefaultPosition,
            wx.DefaultSize,
            wx.VSCROLL
        )

        self.scroll.SetScrollRate(0, 20)

        my_sizer = wx.BoxSizer(wx.VERTICAL)

        # This is for making the text boxes

        self.staticText1 = wx.StaticText(self.scroll, wx.ID_ANY, "The Total Salary", wx.DefaultPosition, wx.Size(240, 40), 0)
        self.staticText1.Wrap(-1)
        self.staticText1.SetFont(wx.Font(9, 74, 90, 92, False, "Consolas"))
        self.staticText1.SetBackgroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_INACTIVEBORDER))
        my_sizer.Add(self.staticText1, 0, wx.ALL, 5)

        self.staticText8 = wx.StaticText(self.scroll, wx.ID_ANY, "Staff ID:", wx.DefaultPosition, wx.DefaultSize, 0)
        self.staticText8.Wrap(-1)
        self.staticText8.SetFont(wx.Font(9, 74, 90, 92, False, "Consolas"))
        my_sizer.Add(self.staticText8, 0, wx.ALL, 5)

        self.textCtrl8 = wx.TextCtrl(self.scroll, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.Size(240, 45), 0)
        my_sizer.Add(self.textCtrl8, 0, wx.ALL, 5)

        self.staticText6 = wx.StaticText(self.scroll, wx.ID_ANY, "Enter First Name:", wx.DefaultPosition, wx.DefaultSize, 0)
        self.staticText6.Wrap(-1)
        self.staticText6.SetFont(wx.Font(9, 74, 90, 92, False, "Consolas"))
        my_sizer.Add(self.staticText6, 0, wx.ALL, 5)

        self.textCtrl6 = wx.TextCtrl(self.scroll, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.Size(240, 45), 0)
        my_sizer.Add(self.textCtrl6, 0, wx.ALL, 5)

        self.staticText7 = wx.StaticText(self.scroll, wx.ID_ANY, "Last Name:", wx.DefaultPosition, wx.DefaultSize, 0)
        self.staticText7.Wrap(-1)
        self.staticText7.SetFont(wx.Font(9, 74, 90, 92, False, "Consolas"))
        my_sizer.Add(self.staticText7, 0, wx.ALL, 5)

        self.textCtrl7 = wx.TextCtrl(self.scroll, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.Size(240, 45), 0)
        my_sizer.Add(self.textCtrl7, 0, wx.ALL, 5)

        self.staticText2 = wx.StaticText(self.scroll, wx.ID_ANY, "Hours Worked:", wx.DefaultPosition, wx.DefaultSize, 0)
        self.staticText2.Wrap(-1)
        self.staticText2.SetFont(wx.Font(9, 74, 90, 92, False, "Consolas", ))
        my_sizer.Add(self.staticText2, 0, wx.ALL, 5)

        self.textCtrl2 = wx.TextCtrl(self.scroll, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.Size(240, 45), 0)
        my_sizer.Add(self.textCtrl2, 0, wx.ALL, 5)

        self.staticText3 = wx.StaticText(self.scroll, wx.ID_ANY, "Dependents:  (Between 1 to 4)", wx.DefaultPosition, wx.DefaultSize, 0)
        self.staticText3.Wrap(-1)
        self.staticText3.SetFont(wx.Font(9, 74, 90, 92, False, "Consolas"))
        my_sizer.Add(self.staticText3, 0, wx.ALL, 5)

        self.textCtrl3 = wx.TextCtrl(self.scroll, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.Size(240, 45), 0)
        my_sizer.Add(self.textCtrl3, 0, wx.ALL, 5)

        self.staticText4 = wx.StaticText(self.scroll, wx.ID_ANY, "Hourly Pay Rate:", wx.DefaultPosition, wx.DefaultSize, 0)
        self.staticText4.Wrap(-1)
        self.staticText4.SetFont(wx.Font(9, 74, 90, 92, False, "Consolas"))
        my_sizer.Add(self.staticText4, 0, wx.ALL, 5)
        self.textCtrl4 = wx.TextCtrl(self.scroll, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.Size(240, 45), 0)
        my_sizer.Add(self.textCtrl4, 0, wx.ALL, 5)

        self.staticText5 = wx.StaticText(self.scroll, wx.ID_ANY, "Enter Basic Salary:", wx.DefaultPosition, wx.DefaultSize, 0)
        self.staticText5.Wrap(-1)
        self.staticText5.SetFont(wx.Font(9, 74, 90, 92, False, "Consolas"))
        my_sizer.Add(self.staticText5, 0, wx.ALL, 5)
        self.textCtrl5 = wx.TextCtrl(self.scroll, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.Size(240, 45), 0)
        my_sizer.Add(self.textCtrl5, 0, wx.ALL, 5)

        # This is for making the buttons

        my_btn1 = wx.Button(self.scroll, wx.ID_ANY, "CALCULATE", wx.DefaultPosition, wx.Size(240, 25), 0)
        my_btn1.SetBackgroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_ACTIVECAPTION))
        my_btn1.SetForegroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_INFOTEXT))
        my_sizer.Add(my_btn1, 0, wx.ALL, 5)

        my_btn2 = wx.Button(self.scroll, wx.ID_ANY, "CLOSE", wx.DefaultPosition, wx.Size(240, 25), 0)
        my_btn2.SetBackgroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_ACTIVECAPTION))
        my_btn2.SetForegroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_INFOTEXT))
        my_sizer.Add(my_btn2, 0, wx.ALL, 5)

        # Set the sizer inside the scrollable window
        self.scroll.SetSizer(my_sizer)

        # Calculate the virtual size of the contents
        self.scroll.FitInside()

        # Create the main frame sizer
        frame_sizer = wx.BoxSizer(wx.VERTICAL)
        frame_sizer.Add(self.scroll, 1, wx.EXPAND)

        self.SetSizer(frame_sizer)

        self.Layout()
        self.Centre(wx.BOTH)
        self.Show()
        # To Make The Buttons Actually Do Something
        my_btn1.Bind(wx.EVT_BUTTON, self.doInt)
        my_btn2.Bind(wx.EVT_BUTTON, self.doClose)

    def __del__(self):
        pass


    def doInt(self, event):
        try:
            uuid = int(self.textCtrl5.GetValue())
            firstname = self.textCtrl6.GetValue()
            lastname = self.textCtrl7.GetValue()

            worked = int(self.textCtrl2.GetValue())
            dependent = int(self.textCtrl3.GetValue())
            rate = int(self.textCtrl4.GetValue())
            dependents = int(self.textCtrl3.GetValue())

            if dependents < 1 or dependents > 4:
                self.staticText1.SetLabel("Invalid dependents: Must be between 1 and 4")
                return

            GrossPay = int(self.textCtrl4.GetValue()) * int(self.textCtrl3.GetValue())
            Salary = int(self.textCtrl5.GetValue()) + (
                    int(GrossPay) - (int(self.textCtrl2.GetValue()) * int(0.04 * GrossPay)))
            result = str(Salary)
            if int(self.textCtrl5.GetValue()) >= 50000:
                self.staticText1.SetLabel(result)
            else:
                self.staticText1.SetLabel("Basic Salary must be greater than or equal to 50000")
                SNASUsalary_sql_query = """
                                INSERT INTO SNASUsalary
                                VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
                                """

                t = (uuid, firstname, lastname, Salary, dependent,
                     rate, worked, result)
                cur.execute(SNASUsalary_sql_query, t)
                dbl_connection.commit()

                print(cur.rowcount, "Record Inserted")

        except:
            self.staticText1.SetLabel("Invalid Expression")

    def doClose(self, event):
        self.Close()


if __name__ == "__main__":
    app = wx.App()
    frame = MyFrame(None, None, None, None, None, None, None,None)
    app.MainLoop()
