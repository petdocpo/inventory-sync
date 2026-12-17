Set shell = CreateObject("Wscript.Shell")
shell.CurrentDirectory = "C:\Users\PETDOC\inventory-sync"
shell.Run "cmd.exe /c ""C:\Users\PETDOC\inventory-sync\start_ocr_agent.cmd""", 0, False
