from extrapolateddebug import debug
import time
from datetime import datetime
debug.init()

debug.divider("EXTRAPOLATED DEBUG")
time.sleep(1)

debug.warn("hello")
debug.info("hello")

def doing_a_thing():

    stop_loop_number = 0
    while stop_loop_number <= 10:
        debug.warn("helloo")
        debug.info(stop_loop_number)
        debug.info(stop_loop_number, color_rgb=(0,0,255))

        debug.divider(title=f"batch:{stop_loop_number}")
        time.sleep(0.0001)
        stop_loop_number += 1

    debug.info("aodwuawoidjawkdawd")
    debug.warn("finished")
    print("compare the difference")
    debug.divider(divider_length=501)

    debug.divider(title="aser")
    debug.divider()

    debug.info("testing ")

    divider_length = 1
    while divider_length < 10:
        debug.divider(divider_length=divider_length, title=str(divider_length), end_caps=("{ball","ball}"))
        divider_length += 2

def ask_a_thing():
    text_input = input("give me a text bro: ")

    debug.divider(text_input)

start_time = datetime.now()

doing_a_thing()

debug.divider()
debug.divider("FINISHED", indicator="!")
debug.divider("Elapsed time: " + str(datetime.now()-start_time))

debug.divider(indicator="!")
debug.divider("reference")

ask_a_thing()