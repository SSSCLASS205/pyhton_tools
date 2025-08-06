import threading
import time

# Create an event object
event = threading.Event()

def worker():
    print("Worker thread waiting for event...")
    event.wait()  # Wait until the event is set
    print("Worker thread proceeding!")

def trigger():
    print("Triggering event in 2 seconds...")
    time.sleep(2)
    event.set()  # Set the event, unblocking the waiting thread

# Create threads
worker_thread = threading.Thread(target=worker)
trigger_thread = threading.Thread(target=trigger)

# Start threads
worker_thread.start()
trigger_thread.start()

# Wait for threads to finish
worker_thread.join()
trigger_thread.join()
