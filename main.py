import os
line = "I am at 1% because your ex texted 'we need to talk' and I have been holding my breath ever since. Plug me in or let me die dramatic."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt","w",encoding="utf-8").write(line+"\n")
