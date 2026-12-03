import wx
import wx.xrc



class ThisFrame(wx.Frame):

    def __init__(self, parent, prof_salary, doct_salary, masters_salary, post_grad_salary,
                 senior_nasu_salary, junior_nasu_salary):
        wx.Frame.__init__(self, parent, id=wx.ID_ANY, pos=wx.Point(0,30),
                          size=wx.Size(800, 600), style=wx.DEFAULT_FRAME_STYLE & ~(wx.RESIZE_BORDER | wx.MAXIMIZE_BOX)
)

        self.button1 = prof_salary
        self.button2 = doct_salary
        self.button3 = masters_salary
        self.button4 = post_grad_salary
        self.button5 = senior_nasu_salary
        self.button6 = junior_nasu_salary

        self.SetSizeHints(wx.DefaultSize, wx.DefaultSize)
        self.title = wx.StaticText(
            self,
            wx.ID_ANY,
            "UNIVERSITY SALARY METRICS",
            pos=wx.Point(0, 30),
            size=wx.Size(800, 40),
            style=wx.ALIGN_CENTER_HORIZONTAL
        )
        self.title.SetFont(
            wx.Font(
                18,
                wx.FONTFAMILY_SWISS,
                wx.FONTSTYLE_NORMAL,
                wx.FONTWEIGHT_BOLD
            )
        )

        self.button1 = wx.Button(self, wx.ID_ANY, "Professor", wx.Point(50,100), wx.Size(300, 60), 0)
        self.button1.SetBackgroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_ACTIVECAPTION))
        self.button1.SetForegroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_INFOTEXT))
        wx.ALIGN_LEFT | wx.ALL, 10

        self.button2 = wx.Button(self, wx.ID_ANY, "Doctorate", wx.Point(350,100), wx.Size(300, 60), 0)
        self.button2.SetBackgroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_ACTIVECAPTION))
        self.button2.SetForegroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_INFOTEXT))
        wx.ALIGN_RIGHT| wx.ALL,10

        self.button3 = wx.Button(self, wx.ID_ANY, "Masters", wx.Point(50,200), wx.Size(300, 60), 0)
        self.button3.SetBackgroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_ACTIVECAPTION))
        self.button3.SetForegroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_INFOTEXT))
        wx.ALIGN_LEFT | wx.ALL, 10

        self.button4 = wx.Button(self, wx.ID_ANY, "Post Graduate", wx.Point(350,200), wx.Size(300, 60), 0)
        self.button4.SetBackgroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_ACTIVECAPTION))
        self.button4.SetForegroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_INFOTEXT))
        wx.ALIGN_RIGHT | wx.ALL, 10

        self.button5 = wx.Button(self, wx.ID_ANY, "Senior NASU Salary", wx.Point(50,300), wx.Size(300, 60), 0)
        self.button5.SetBackgroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_ACTIVECAPTION))
        self.button5.SetForegroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_INFOTEXT))
        wx.ALIGN_LEFT | wx.ALL, 10

        self.button6 = wx.Button(self, wx.ID_ANY, "Junior NASU Salary", wx.Point(350,300), wx.Size(300, 60), 0)
        self.button6.SetBackgroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_ACTIVECAPTION))
        self.button6.SetForegroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_INFOTEXT))
        wx.ALIGN_RIGHT | wx.ALL, 10

        main_btn = wx.Button(self, wx.ID_ANY, "CLOSE", wx.Point(250,400), wx.Size(300, 60), 0)
        main_btn.SetBackgroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_ACTIVECAPTION))
        main_btn.SetForegroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_INFOTEXT))
        wx.ALIGN_CENTER | wx.ALL, 10

        self.Layout()
        self.Show()
        self.Centre(wx.BOTH)

        self.button1.Bind(wx.EVT_BUTTON, self.first_link)
        self.button2.Bind(wx.EVT_BUTTON, self.second_link)
        self.button3.Bind(wx.EVT_BUTTON, self.third_link)
        self.button4.Bind(wx.EVT_BUTTON, self.fourth_link)
        self.button5.Bind(wx.EVT_BUTTON, self.fifth_link)
        self.button6.Bind(wx.EVT_BUTTON, self.sixth_link)
        main_btn.Bind(wx.EVT_BUTTON, self.close)

    def __del__(self):
        pass

    def first_link(self, event):
        import ProfSalary as Ps
        event = Ps.MyFrame(self, None, None, None, None, None, None)

    def second_link(self, event):
        import DoctSalary as Ds
        event = Ds.MyFrame(self, None, None, None, None, None, None)

    def third_link(self, event):
        import MastersSalary as Ms
        event = Ms.MyFrame(self, None, None, None,None, None, None)

    def fourth_link(self, event):
        import PostGsalary as Pg
        event = Pg.MyFrame(self, None, None, None,None, None, None)

    def fifth_link(self, event):
        import SNASUsalary as Sn
        event = Sn.MyFrame(self, None, None, None, None,None, None,None)

    def sixth_link(self, event):
        import JNASUsalary as Jn
        event = Jn.MyFrame(self, None, None, None, None,None, None,None)

    def close(self, event):
        self.Close()


app = wx.App()
Frame = ThisFrame(None, None, None, None, None, None, None)
app.MainLoop()
