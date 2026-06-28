import time
class TimerError(Exception):
    """A custom exception used to report errors in use of Timer class"""

class Timer:
    def __init__(self):
        self._start_time = None
        self._elapsed_time = None
        
    def start(self):
        if self._start_time is not None:
            raise TimerError("Timer is running. Use .stop()")
        self._start_time = time.perf_counter()
        
    
    def stop(self):
        if self._start_time is None:
            raise TimerError("Timer is not running. Use .start()")
        self._elapsed_time = time.perf_counter() - self._start_time
        self._start_time = None
        
    def elapsed(self):
        if self._elapsed_time is None:
            raise TimerError("Timer has not been run yet. Use .start()")
        return (self._elapsed_time)
    
    def __str__(self):
        return (str(self._elapsed_time))
    
    
t =Timer()
for j in range(4,9):
    t.start()
    n=0
    for i in range(10**j):
        n=n+1
    t.stop()
    print(j,t)