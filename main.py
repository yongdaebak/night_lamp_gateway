pir_reading = 0

def on_forever():
    global pir_reading
    pir_reading = pins.digital_read_pin(DigitalPin.P0)
    basic.show_number(pir_reading)
basic.forever(on_forever)
