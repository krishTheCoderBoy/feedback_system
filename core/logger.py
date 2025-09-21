from datetime import datetime

class Logger:
    def __init__(self, logfile="app.log"):
        self.logfile = logfile

    def write_log(self, message):
        with open(self.logfile, "a") as f:
            f.write(f"{datetime.now()} - {message}\n")
