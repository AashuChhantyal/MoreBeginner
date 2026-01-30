from pyinstrument import Profiler

def process_data():
    return [i**2 for i in range(10_00_00_000)]

profiler = Profiler()
profiler.start()
process_data()
profiler.stop()
# profiler.print()
profiler.open_in_browser()