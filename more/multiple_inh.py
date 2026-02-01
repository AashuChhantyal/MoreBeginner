# Supporting Class
class Loggable:
    def __init__(self):
        self.title = ''
    def log(self):
        print('Log Message from ' + self.title)

class Connection:
    def __init__(self):
        self.server = ''
    def connect(self):
        print('Connecting to database on ' + self.server)
    

def framework(item):
    if isinstance(item, Connection):
        item.connect()
    if isinstance(item, Loggable):
        item.log()

# Use the framework
# Inherit from Connection and Loggable
class SqlDatabase(Connection, Loggable):
    def __init__(self):
        self.title = 'Sql Connection Demo'
        self.server = 'Some_Server'

# Create an instance of our class
sql_connection = SqlDatabase()

class JustLog(Loggable):
    def __init__(self):
        self.title = 'Just Logging'

just_log= JustLog

# Use our framework
# Connects and logs
framework(sql_connection)
framework(just_log) 